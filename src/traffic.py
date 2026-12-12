"""Small car-following experiment, SI units, positions unwrapped along a ring."""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np

COUNT = 22
LENGTH = 275.0
CAR = 4.4
INTERVAL = LENGTH / COUNT
SPEED = 7.5
HZ = 30
BRAKE = 1.6
SWITCH = 32
END = 80


@dataclass
class State:
    x: np.ndarray
    v: np.ndarray
    a: np.ndarray

    @property
    def gaps(self):
        return distances(self.x) - CAR


def distances(x):
    delta = np.roll(x, -1) - x
    delta[-1] += LENGTH
    return delta


def acceleration(x, v, t, controlled):
    d = distances(x)
    dv = np.roll(v, -1) - v
    target = np.clip(SPEED + 1.85 * (d - INTERVAL), 0, 12.5)
    a = (target - v) / 0.8 + 0.75 * dv
    if 0 <= t < BRAKE:
        a[0] = -3.0
    if controlled and t >= SWITCH:
        # Keep a steady pace across large gaps. React to closing distance.
        a[0] = 0.8 * (SPEED - v[0]) + 0.6 * min(0.0, 0.6 * (d[0] - INTERVAL) + dv[0])
    return np.clip(a, -5.0, 2.5)


@lru_cache(maxsize=2)
def run(controlled=False):
    x = np.arange(COUNT) * INTERVAL
    v = np.full(COUNT, SPEED)
    samples = []
    for frame in range(END * HZ + 1):
        a = acceleration(x, v, frame / HZ, controlled)
        samples.append(State(x, v, a))
        next_v = np.maximum(0.0, v + a / HZ)
        x = x + (v + next_v) / (2 * HZ)
        v = next_v
    return samples


def sample(t, controlled=False):
    if t < 0:
        return State(
            np.arange(COUNT) * INTERVAL + t * SPEED, np.full(COUNT, SPEED), np.zeros(COUNT)
        )
    return run(controlled)[round(t * HZ)]


if __name__ == "__main__":
    for b in [False, True]:
        samples = run(b)
        print("B" if b else "A", "min. Stoßstangenabstand", min(s.gaps.min() for s in samples))
        for t in (1.6, 32, 38, 40, 41, 41.5, 42, 44, 58, 80):
            s = sample(t, b)
            v = s.v * 3.6
            print(
                f"{t:4} s  Gelb {v[0]:5.2f} km/h  min {v.min():5.2f}  unter 1 km/h {(v < 1).sum()}  Lücke {s.gaps[0]:5.2f} m"
            )
