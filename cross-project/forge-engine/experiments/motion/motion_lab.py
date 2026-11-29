"""Small original CPU study of positional constraints and sample-accurate event bake."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import random
import statistics
import sys
import time
import wave
from array import array
from pathlib import Path

HERE = Path(__file__).resolve().parent
VARIANTS = (("preview", 1), ("bake", 8))


def dump(data, path):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_fixture(path):
    fixture = json.loads(path.read_text(encoding="utf-8"))
    assert fixture["schema"] == 1
    clocks(fixture)
    return fixture


def exact_divide(a, b):
    quotient, remainder = divmod(a, b)
    if remainder:
        raise ValueError(f"tick base cannot represent {a}/{b}")
    return quotient


def clocks(spec):
    rate = spec["timeline_ticks_per_second"]
    numerator, denominator = spec["picture_rate"]
    return (
        exact_divide(rate, spec["physics_hz"]),
        exact_divide(rate * denominator, numerator),
        exact_divide(rate, spec["sample_rate"]),
    )


def length(x, y, z):
    return math.sqrt(x * x + y * y + z * z)


def grid(spec):
    cols, rows, spacing = spec["cols"], spec["rows"], spec["spacing_m"]
    pins = {0, cols - 1}
    positions = [
        [(x - (cols - 1) / 2) * spacing, spec["pinned_height_m"] - y * spacing, 0.0]
        for y in range(rows)
        for x in range(cols)
    ]
    constraints = []
    for y in range(rows):
        for x in range(cols):
            a = y * cols + x
            for dx, dy, kind in ((1, 0, "stretch"), (0, 1, "stretch"), (1, 1, "stretch"),
                                 (-1, 1, "stretch"), (2, 0, "bend"), (0, 2, "bend")):
                if 0 <= x + dx < cols and 0 <= y + dy < rows:
                    b = (y + dy) * cols + x + dx
                    compliance = spec[f"{kind}_compliance_m_per_n"]
                    constraints.append((a, b, math.hypot(dx, dy) * spacing, compliance, kind))
    return positions, constraints, pins


def sphere_at(spec, elapsed):
    start = spec["collider_start_s"]
    stop = spec["collider_stop_s"]
    ratio = min(1.0, max(0.0, (elapsed - start) / (stop - start)))
    z = spec["collider_initial_z_m"] * (1.0 - ratio) + spec["collider_final_z_m"] * ratio
    x, y = spec["collider_center_xy_m"]
    return x, y, z


def constrain(points, constraints, masses, steps, dt):
    # Lambda accumulates inside a step and is reset at the next step.
    lambdas = [0.0] * len(constraints)
    for _ in range(steps):
        for index, (a, b, norm, compliance, _) in enumerate(constraints):
            aa, bb = points[a], points[b]
            dx, dy, dz = aa[0] - bb[0], aa[1] - bb[1], aa[2] - bb[2]
            distance = length(dx, dy, dz)
            wa, wb = masses[a], masses[b]
            if distance <= 1e-10 or wa + wb == 0:
                continue
            alpha = compliance / (dt * dt)
            change = (-(distance - norm) - alpha * lambdas[index]) / (wa + wb + alpha)
            lambdas[index] += change
            for axis, component in enumerate((dx, dy, dz)):
                offset = change * component / distance
                aa[axis] += wa * offset
                bb[axis] -= wb * offset


def collide(points, pins, center, radius):
    first = None
    overlaps = 0
    for index, point in enumerate(points):
        if index in pins:
            continue
        vector = tuple(k - c for k, c in zip(point, center))
        distance = length(*vector)
        if distance < radius:
            direction = [0.0, 0.0, -1.0] if distance < 1e-10 else [v / distance for v in vector]
            point[:] = [c + n * radius for c, n in zip(center, direction)]
            overlaps += 1
            if first is None:
                first = (index, list(point), direction)
    return first, overlaps


def strip_endpoint_error(points, constraints):
    errors = []
    for a, b, norm, _, kind in constraints:
        if kind == "stretch":
            distance = length(*(u - v for u, v in zip(points[a], points[b])))
            errors.append(abs(distance - norm) / norm)
    return max(errors)


def rounded(points):
    return [[round(value, 8) for value in point] for point in points]


def state_checksum(frames):
    data = json.dumps(frames, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def simulate(spec, steps):
    positions, constraints, pins = grid(spec)
    prev = [v.copy() for v in positions]
    masses = [0.0 if i in pins else 1.0 for i in range(len(positions))]
    dt = 1.0 / spec["physics_hz"]
    step_tick, frame_tick, _ = clocks(spec)
    total_steps = round(spec["seconds"] * spec["physics_hz"])
    frames = [{"t": 0, "points_m": rounded(positions)}]
    first_event = None
    worst_stretch = 0.0
    final_error = None
    minimum_gap = math.inf
    peak_contacts = 0
    next_picture = frame_tick
    radius = spec["collider_radius_m"]
    times = []

    for step in range(1, total_steps + 1):
        start = time.perf_counter_ns()
        center = sphere_at(spec, step * dt)
        prior_positions = [point.copy() for point in positions]
        for index, point in enumerate(positions):
            if index in pins:
                continue
            speed = [(now - before) * (1.0 - spec["damping_per_step"])
                     for now, before in zip(point, prev[index])]
            for axis, component in enumerate(speed):
                point[axis] += component
            point[1] -= spec["cloth_gravity_m_s2"] * dt * dt
        prev = prior_positions
        constrain(positions, constraints, masses, steps, dt)
        collision, overlaps = collide(positions, pins, center, radius)
        if collision and first_event is None:
            index, point, normal = collision
            first_event = {
                "id": "synthetic-sash-contact-001",
                "type": "surface_contact",
                "tick": step * step_tick,
                "vertex_id": index,
                "position_m": rounded([point])[0],
                "normal": rounded([normal])[0],
            }
        peak_contacts = max(peak_contacts, overlaps)
        final_error = strip_endpoint_error(positions, constraints)
        worst_stretch = max(worst_stretch, final_error)
        gap = min(length(*(x - c for x, c in zip(point, center))) - radius
                  for i, point in enumerate(positions) if i not in pins)
        minimum_gap = min(minimum_gap, gap)
        while next_picture <= step * step_tick:
            ratio = (next_picture - (step - 1) * step_tick) / step_tick
            points = rounded([[old * (1.0 - ratio) + new * ratio
                               for old, new in zip(aa, bb)] for aa, bb in zip(prev, positions)])
            frames.append({"t": next_picture, "points_m": points})
            next_picture += frame_tick
        times.append((time.perf_counter_ns() - start) / 1_000_000)

    assert first_event is not None, "fixture did not produce a collision"
    assert minimum_gap > -1e-9, "post-projection point penetrates sphere"
    metrics = {
        "points": len(positions), "constraints": len(constraints), "steps": total_steps,
        "frames": len(frames), "solver_iterations": steps,
        "minimum_collider_gap_m": minimum_gap, "peak_contact_count": peak_contacts,
        "max_relative_edge_error": worst_stretch, "final_relative_edge_error": final_error,
        "milliseconds_per_tick_median": statistics.median(times),
        "milliseconds_per_tick_p95": sorted(times)[math.ceil(0.95 * len(times)) - 1],
        "baked_frames_sha256": state_checksum(frames),
    }
    return metrics, first_event, frames


def sound(spec, onset, duration_samples):
    rate = spec["sample_rate"]
    attack = round(spec["sound_attack_s"] * rate)
    complete = round(spec["sound_duration_s"] * rate)
    noise = random.Random(spec["sound_seed"])
    samples = array("h", [0]) * duration_samples
    one_pole = 0.0

    for index in range(min(complete, len(samples) - onset)):
        elapsed = index / rate
        envelope = min(1.0, index / attack) * math.exp(-20.0 * elapsed)
        white = noise.uniform(-1.0, 1.0)
        one_pole += 0.16 * (white - one_pole)
        sweep = 500.0 * elapsed - 720.0 * elapsed * elapsed
        value = 0.62 * envelope * (0.55 * math.sin(math.tau * sweep) + 0.45 * one_pole)
        samples[onset + index] = round(max(-1.0, min(1.0, value)) * 32767)
    return samples


def write_audio(spec, event, out):
    rate = spec["sample_rate"]
    _, _, audio_tick = clocks(spec)
    onset = exact_divide(event["tick"], audio_tick)
    samples = sound(spec, onset, round(spec["seconds"] * rate))
    nonzero = next(i for i, value in enumerate(samples) if value != 0)
    peak = max(abs(value) for value in samples)
    assert 0 < peak < 32767
    assert 0 <= nonzero - onset <= 3
    # PCM in RIFF is little endian.
    if sys.byteorder == "big":
        samples.byteswap()
    path = out / "contact.wav"
    with wave.open(str(path), "wb") as stream:
        stream.setnchannels(1)
        stream.setsampwidth(2)
        stream.setframerate(rate)
        stream.writeframes(samples.tobytes())
    with wave.open(str(path), "rb") as stream:
        assert stream.getframerate() == rate
        assert stream.getnframes() == len(samples)

    return {"clock_ticks_per_sample": audio_tick, "event_sample_index": onset,
            "first_nonzero_sample_index": nonzero, "first_nonzero_latency_samples": nonzero - onset,
            "absolute_peak_dbfs": 20 * math.log10(peak / 32767), "sample_count": len(samples),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def write_preview_svg(spec, frame, event, svg_path):
    radius = spec["collider_radius_m"]
    center = sphere_at(spec, frame["t"] / spec["timeline_ticks_per_second"])
    points = frame["points_m"]

    def pixel(point):
        x, y, z = point
        return 230 + x * 345 + z * 140, 365 - y * 265 - z * 110

    marks = []
    edge_color = "#146872"
    cols = spec["cols"]
    for i, point in enumerate(points):
        x1, y1 = pixel(point)
        if i % cols < cols - 1:
            x2, y2 = pixel(points[i + 1])
            marks.append(f'<path d="M {x1:.3f} {y1:.3f} L {x2:.3f} {y2:.3f}"/>')
        if i + cols < len(points):
            x2, y2 = pixel(points[i + cols])
            marks.append(f'<path d="M {x1:.3f} {y1:.3f} L {x2:.3f} {y2:.3f}"/>')
    x, y = pixel(center)
    r = 270 * radius
    ex, ey = pixel(event["position_m"])
    img = (
        '<svg viewBox="0 0 460 370" xmlns="http://www.w3.org/2000/svg" role="img" '
        'aria-label="Projeção de uma malha sintética com esfera e marca do primeiro contato">'
        '<rect width="460" height="370" fill="#f3faf9"/>'
        '<text x="26" y="35" fill="#173c3f" font-family="sans-serif" font-size="17">'
        'Retalho preso em dois pontos</text>'
        f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r:.3f}" fill="#ffa676" opacity=".35"/>'
        f'<g fill="none" stroke="{edge_color}" stroke-width="1.4">{"".join(marks)}</g>'
        f'<circle cx="{ex:.3f}" cy="{ey:.3f}" r="4" fill="#a32924"/>'
        '<text x="26" y="348" fill="#173c3f" font-family="sans-serif" font-size="12">'
        'Projeção da malha · esfera em laranja · primeiro contato em vermelho</text>'
        '</svg>\n'
    )
    svg_path.write_text(img, encoding="utf-8")


def run(spec, out):
    out.mkdir(parents=True, exist_ok=True)
    results = {}
    baked = None
    event = None
    step_tick, frame_tick, _ = clocks(spec)

    for name, steps in VARIANTS:
        metrics, candidate_event, frames = simulate(spec, steps)
        repeat, repeat_event, _ = simulate(spec, steps)
        assert metrics["baked_frames_sha256"] == repeat["baked_frames_sha256"]
        assert candidate_event == repeat_event
        metrics["repeat_same_host_exact"] = True
        metrics["first_contact_tick"] = candidate_event["tick"]
        results[name] = metrics
        if name == "bake":
            baked = frames
            event = candidate_event

    assert results["bake"]["max_relative_edge_error"] < results["preview"]["max_relative_edge_error"]
    assert baked is not None and event is not None
    frame_index = math.ceil(event["tick"] / frame_tick)
    frame = baked[frame_index]
    assert frame["t"] >= event["tick"] and frame["t"] - event["tick"] < frame_tick
    schedule = dict(event)
    schedule.update({
        "timeline_ticks_per_second": spec["timeline_ticks_per_second"],
        "appearance_frame": frame_index,
        "appearance_frame_tick": frame["t"],
        "frame_quantization_ticks": frame["t"] - event["tick"],
        "vfx_duration_ticks": round(spec["particle_lifetime_s"] * spec["timeline_ticks_per_second"]),
        "vfx_seed": spec["sound_seed"],
    })

    dump(schedule, out / "contact-event.json")
    dump({"version": 1, "units": "m", "ticks_per_second": spec["timeline_ticks_per_second"],
          "cols": spec["cols"], "rows": spec["rows"], "frames": baked}, out / "cloth-bake.json")
    write_preview_svg(spec, frame, event, out / "contact.svg")
    audio = write_audio(spec, event, out)
    result = {
        "scope": "synthetic CPU only",
        "fixture_id": spec["id"],
        "frame_ticks": frame_tick,
        "physics_step_ticks": step_tick,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "python": sys.version.split()[0],
        "variants": results,
        "audio": audio,
        "event": schedule,
    }
    dump(result, out / "results.json")
    print(json.dumps(result, indent=2, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", default=HERE / "fixture.json", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    run(read_fixture(args.fixture), args.out)


if __name__ == "__main__":
    main()
