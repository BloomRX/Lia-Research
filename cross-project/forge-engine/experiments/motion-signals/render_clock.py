"""Check time base and held frames with FFmpeg and a synthetic scene."""
import argparse
import json
import statistics
import subprocess
import time
from hashlib import sha256
from pathlib import Path


FPS, WIDTH, HEIGHT, COUNT = 30, 320, 180, 90


def rgb_frame(stage):
    pixel_rows = bytearray()
    background = bytes((20, 17, 34))
    fill = bytes((246, 113, 155))
    block_width = 48 + stage * 64
    for y in range(HEIGHT):
        if 78 <= y < 102:
            row = background * 32 + fill * block_width + background * (WIDTH - block_width - 32)
        else:
            row = background * WIDTH
        pixel_rows.extend(row)
    return bytes(pixel_rows)


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    planes = [rgb_frame(stage) for stage in range(3)]
    pixels = b"".join(planes[i // 30] for i in range(COUNT))
    (out / "frame-030.ppm").write_bytes(
        f"P6\n{WIDTH} {HEIGHT}\n255\n".encode("ascii") + planes[1]
    )
    findings = {}
    for mode in ("cfr", "vfr"):
        target = out / f"{mode}.mp4"
        options = [] if mode == "cfr" else ["-vf", r"select=eq(n\,0)+eq(n\,30)+eq(n\,60)+eq(n\,89)"]
        args = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}",
                "-framerate", str(FPS), "-i", "pipe:0", *options, "-fps_mode", mode,
                "-threads", "1", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(target)]
        wall = []
        for _ in range(5):
            start = time.perf_counter()
            subprocess.run(args, input=pixels, check=True, timeout=30)
            wall.append(time.perf_counter() - start)
        result = subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams",
             "-show_frames", "-show_entries",
             "stream=duration,nb_frames,time_base:frame=best_effort_timestamp_time",
             "-of", "json", str(target)], timeout=10,
        )
        decoded = json.loads(result)
        stream = decoded["streams"][0]
        pts = [float(frame["best_effort_timestamp_time"]) for frame in decoded["frames"]]
        expected = list(range(COUNT)) if mode == "cfr" else [0, 30, 60, 89]
        if (abs(float(stream["duration"]) - 3.0) > 1e-6
                or int(stream["nb_frames"]) != len(expected)
                or len(pts) != len(expected)
                or any(abs(t - n / FPS) > 1e-6 for t, n in zip(pts, expected))):
            raise ValueError(f"Unexpected duration/count/PTS for {mode}: {stream}, {pts}")
        findings[mode] = {
            "frames": len(pts), "duration_s": float(stream["duration"]), "bytes": target.stat().st_size,
            "median_encode_wall_s": round(statistics.median(wall), 6),
            "pts_samples": [pts[0], pts[-1]], "time_base": stream["time_base"],
            "max_pts_gap_s": round(max(b - a for a, b in zip(pts, pts[1:])), 6),
        }
    version = subprocess.check_output(["ffmpeg", "-version"], encoding="utf-8").splitlines()[0]
    return {"ffmpeg": version, "input_rgb_sha256": sha256(pixels).hexdigest(), "output": findings,
            "still_raw_sha256": sha256(planes[1]).hexdigest(), "dimensions": [WIDTH, HEIGHT], "fps": FPS}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.output), indent=2, sort_keys=True))
