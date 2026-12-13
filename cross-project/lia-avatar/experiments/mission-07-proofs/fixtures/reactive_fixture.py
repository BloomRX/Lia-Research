"""Synthetic behavioral proposal; standalone experiment, no product changes."""
from dataclasses import dataclass
from math import exp, isfinite, sin, tau

STEP_HZ = 240
H = 1 / STEP_HZ


@dataclass
class Reactor:
    filtered: float = 0
    charge: float = 0
    active: bool = False
    next_edge: float = 0
    age: float = 0

    def reset(self):
        self.filtered = self.charge = self.next_edge = self.age = 0
        self.active = False

    def step(self, movement: float | None, clock: float) -> bool:
        valid = movement is not None and isfinite(movement)
        self.age = 0 if valid else self.age + H
        if not valid and self.age >= .25:
            self.filtered = self.charge = 0
            self.active = False
        amplitude = min(abs(movement), 2.) if valid else 0.
        self.filtered += (amplitude - self.filtered) * (1 - exp(-H / .07))
        self.charge = min(1., self.charge * exp(-H / .70) + max(0., self.filtered - .25) * H * 2.4)
        if self.active and self.charge <= .25:
            self.active = False
        if valid and not self.active and self.charge >= .62 and clock >= self.next_edge:
            self.active = True
            self.next_edge = clock + 1.5
            return True
        return False


def simulate(rate, pattern, seconds=5, present_gap=False):
    reactor = Reactor()
    processed, events = 0, []
    if isinstance(rate, int):
        presentation = range(STEP_HZ // rate, seconds * STEP_HZ + 1, STEP_HZ // rate)
    else:
        presentation = rate
    for tick in presentation:
        # Timestamps of tracking samples are independent of render scheduling.
        # Long UI stalls classify the source as stale in this fixture.
        if present_gap and tick - processed > 60:
            for substep in range(processed + 1, tick + 1):
                reactor.step(None, substep / STEP_HZ)
            processed = tick
            continue
        for substep in range(processed + 1, tick + 1):
            t = substep / STEP_HZ
            if reactor.step(pattern(t), t):
                events.append(substep)
        processed = tick
    return events, reactor


def sustained(t):
    return .95 if .5 <= t < 1.75 or 3.0 <= t < 4.2 else .02


expected, _ = simulate(60, sustained)
assert len(expected) == 2
for rate in (15, 30, 60, 120):
    observed, _ = simulate(rate, sustained)
    assert observed == expected, (rate, observed, expected)
    print(f'{rate:3} fps sustained edge seconds =', [round(t / STEP_HZ, 6) for t in observed])

jittery = []
end = 0
for i in range(2000):
    end += (3, 9, 2, 15, 4, 10)[i % 6]
    jittery.append(min(end, 5 * STEP_HZ))
    if end >= 5 * STEP_HZ:
        break
assert simulate(jittery, sustained)[0] == expected
assert simulate(60, lambda t: 1.4 if .5 <= t < .55 else .045)[0] == []
assert simulate(60, lambda t: .15 + .2*sin(tau*27*t) + .07*sin(tau*11*t))[0] == []
assert simulate(60, lambda t: .96 if .5 <= t < .72 else None if .72 <= t < 2.1 else .02)[0] == []
assert simulate(60, lambda t: float('nan') if 1. <= t < 2. else .02)[0] == []
assert simulate(60, lambda t: .98 if .5 < t < 4. else .01)[0] == [
    simulate(60, lambda t: .98 if .5 < t < 4. else .01)[0][0]
]
assert simulate(60, lambda t: 2 if .3 < t < .85 or 1.10 < t < 1.70 else None)[0] == [
    simulate(60, lambda t: 2 if .3 < t < .85 or 1.10 < t < 1.70 else None)[0][0]
]
gapped = [t for t in range(4, 1201, 4) if not 120 < t <= 390]
events, _ = simulate(gapped, lambda t: 1.1 if .5 < t < 1.6 else .02, present_gap=True)
assert events == []
first, second = Reactor(), Reactor()
for i in range(1, 200):
    first.step(.98, i * H)
    second.step(0., i * H)
assert first.active and second.charge == 0 and not second.active
first.reset()
assert first.age == first.filtered == first.charge == first.next_edge == 0 and not first.active
assert not first.step(0., 200*H)
print('jitter, impulse, tracking noise, dropout, NaN, hold, cooldown, large stall, reset, instance isolation: PASS')
# Evaluate a deliberately asynchronous acquisition clock separately from render FPS.
def offset_signal(t):
    return 1.04 if .523 <= t <= 1.87 else .02

ref = simulate(60, offset_signal)[0]
assert len(ref) == 1
for sample_rate in (15, 30, 60):
    interval = STEP_HZ // sample_rate
    events, _ = simulate(60, lambda t: offset_signal((round(t*STEP_HZ)//interval)*interval/STEP_HZ))
    assert len(events) == 1 and abs(events[0] - ref[0]) <= interval + 1
    print(f'{sample_rate:3} Hz tracking quantization delay =', round((events[0]-ref[0])*1000/STEP_HZ, 3), 'ms')
