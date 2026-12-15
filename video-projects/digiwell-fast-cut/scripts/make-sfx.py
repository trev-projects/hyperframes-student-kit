#!/usr/bin/env python3
"""Synthesize the fast cut's sound design, sample-accurate to the cut times.

Pure standard library (no numpy). Deterministic: the noise source is a fixed-seed
LCG, so every run writes a byte-identical assets/sfx.wav.

Event times are GLOBAL seconds and mirror index.html + the compositions'
timelines. If you retime a beat, retime its event here too.
"""
import math
import struct
import wave
from array import array
from pathlib import Path

SR = 44100
DUR = 17.0
N = int(SR * DUR)
buf = array("f", [0.0]) * N

_seed = 1234567
def noise():
    global _seed
    _seed = (1103515245 * _seed + 12345) & 0x7FFFFFFF
    return _seed / 0x3FFFFFFF - 1.0

def add(start, length, fn):
    i0 = int(start * SR)
    for k in range(int(length * SR)):
        i = i0 + k
        if 0 <= i < N:
            buf[i] += fn(k / SR)

def kick(t0, gain=0.9, base=48):
    ph = [0.0]
    def f(t):
        freq = base + 130 * math.exp(-t * 32)
        ph[0] += 2 * math.pi * freq / SR
        return gain * math.sin(ph[0]) * math.exp(-t * 8.5)
    add(t0, 0.45, f)

def thump(t0, gain=0.45):
    kick(t0, gain, base=85)

def tick(t0, gain=0.22, freq=2600):
    add(t0, 0.035, lambda t: gain * (math.sin(2 * math.pi * freq * t) * 0.7 + noise() * 0.3) * math.exp(-t * 140))

def whoosh(t0, dur=0.42, gain=0.42):
    lp = [0.0]
    def f(t):
        u = t / dur
        cutoff = 0.02 + 0.28 * math.sin(math.pi * u)      # sweeps open then closed
        lp[0] += cutoff * (noise() - lp[0])
        return gain * lp[0] * 3.0 * math.sin(math.pi * u) ** 1.5
    add(t0, dur, f)

def sweep(t0, dur, f0, f1, gain):
    ph = [0.0]
    def f(t):
        u = t / dur
        freq = f0 * (f1 / f0) ** u
        ph[0] += 2 * math.pi * freq / SR
        env = (u ** 2) * (1 - max(0.0, (u - 0.92) / 0.08))
        return gain * env * (math.sin(ph[0]) + 0.15 * noise())
    add(t0, dur, f)

def chime(t0, gain=0.32):
    parts = [(880.0, 1.0), (1318.5, 0.55), (1760.0, 0.3)]
    add(t0, 1.8, lambda t: gain * sum(a * math.sin(2 * math.pi * fr * t) for fr, a in parts) * math.exp(-t * 2.6))

# ---- 120 BPM grid: kick on the beat, hat on the off-beat, until the end card --
BEAT = 0.5
def hat(t0, gain=0.07):
    add(t0, 0.045, lambda t: gain * noise() * math.exp(-t * 90))
t = 0.0
while t < 12.49:
    kick(t, gain=0.75 if (t / BEAT) % 4 == 0 else 0.55)
    hat(t + 0.25)
    t += BEAT
# Word hits in the opener land on eighth notes.
for t0 in (0.25, 0.75):
    thump(t0, gain=0.35)
# Card slams + counter.
for t0 in (1.25, 1.5, 1.75):
    thump(t0, gain=0.4); tick(t0 + 0.01, gain=0.14, freq=1900)
t, step = 1.9, 0.09
while t < 2.55:
    tick(t, gain=0.08, freq=3200); t += step; step = max(0.035, step * 0.85)
# Whips on every cut.
for t0 in (1.25, 2.75, 3.75, 4.75, 5.75, 6.25, 6.75, 7.25, 7.75, 8.25, 9.0, 9.5, 10.0, 10.5, 11.25):
    whoosh(t0 - 0.12, 0.2, 0.3)
# Impacts on the flash frames and the thesis.
kick(3.0, gain=1.0); kick(4.75, gain=0.95)
sweep(4.75, 0.45, 900, 200, 0.07)
# Riser into the end card, then a clean landing.
sweep(11.25, 1.25, 150, 1400, 0.09)
kick(12.5, gain=1.0); chime(12.55, gain=0.3)
whoosh(12.85, 0.7, 0.2)
# Soft pad under the end card.
for i in range(int(SR * 12.4), N):
    tt = i / SR
    env = min(1.0, (tt - 12.4) / 0.6) * min(1.0, max(0.0, (DUR - tt) / 1.4))
    buf[i] += 0.07 * env * (math.sin(2 * math.pi * 98.0 * tt) + 0.6 * math.sin(2 * math.pi * 146.8 * tt + 0.4) + 0.4 * math.sin(2 * math.pi * 196.4 * tt + 1.1))

# ---- Normalize + write -----------------------------------------------------
peak = max(abs(v) for v in buf) or 1.0
scale = 0.89 / peak
out = Path(__file__).resolve().parent.parent / "assets" / "sfx.wav"
with wave.open(str(out), "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v * scale)) * 32767)) for v in buf))
print(f"wrote {out} ({DUR}s, peak normalized from {peak:.2f})")
