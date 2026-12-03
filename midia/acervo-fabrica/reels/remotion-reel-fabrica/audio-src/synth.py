"""Synthesize the music bed and sound-design stems for the MYB reel.

120 BPM (one beat = 0.5 s = 15 frames at 30 fps), so every cut lands on a beat.
Outputs 48 kHz stereo WAVs into the Remotion public/ folder.
"""
import sys
import numpy as np
import soundfile as sf

SR = 48000
BPM = 120
BEAT = 60 / BPM
TOTAL = 31.0
OUT = sys.argv[1]
rng = np.random.default_rng(7)  # seeded: same stems every run


def t(n):
    return np.arange(n) / SR


def env(n, a=0.002, d=0.2):
    x = t(n)
    e = np.minimum(x / a, 1.0) * np.exp(-x / d)
    return e


def kick(level=1.0):
    n = int(0.45 * SR)
    x = t(n)
    f = 45 + 110 * np.exp(-x / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-x / 0.18)
    click = rng.standard_normal(n) * np.exp(-x / 0.003) * 0.25
    return (np.tanh(1.6 * (s + click)) * level).astype(np.float32)


def clap(level=0.5):
    n = int(0.3 * SR)
    x = t(n)
    noise = rng.standard_normal(n)
    # bandpass-ish: difference of smoothed noise
    k = np.ones(8) / 8
    bp = noise - np.convolve(noise, k, "same")
    e = np.zeros(n)
    for off in (0.0, 0.011, 0.022):
        i = int(off * SR)
        e[i:] += np.exp(-(x[: n - i]) / 0.012)
    e += np.exp(-x / 0.05) * 0.5
    return (bp * e * level * 0.5).astype(np.float32)


def hat(level=0.15, decay=0.03):
    n = int(0.12 * SR)
    x = t(n)
    noise = rng.standard_normal(n)
    hp = np.diff(noise, prepend=0)
    return (hp * np.exp(-x / decay) * level).astype(np.float32)


def bass_note(freq, dur, level=0.45):
    n = int(dur * SR)
    x = t(n)
    s = np.sin(2 * np.pi * freq * x) + 0.35 * np.sin(2 * np.pi * 2 * freq * x)
    e = np.minimum(x / 0.005, 1) * np.minimum((dur - x) / 0.03, 1).clip(0, 1)
    return (np.tanh(1.3 * s) * e * level).astype(np.float32)


def pad_chord(freqs, dur, level=0.12):
    n = int(dur * SR)
    x = t(n)
    s = np.zeros(n)
    for f in freqs:
        for det in (-0.004, 0.0, 0.004):
            s += np.sign(np.sin(2 * np.pi * f * (1 + det) * x)) * 0.33
    # one-pole lowpass for warmth
    y = np.zeros(n)
    a = 0.04
    acc = 0.0
    for i in range(0, n, 1):
        acc += a * (s[i] - acc)
        y[i] = acc
    e = np.minimum(x / 0.4, 1) * np.minimum((dur - x) / 0.4, 1).clip(0, 1)
    return (y * e * level / len(freqs)).astype(np.float32)


def place(buf, sig, at, gain=1.0):
    i = int(round(at * SR))
    j = min(len(buf), i + len(sig))
    if i < len(buf):
        buf[i:j] += sig[: j - i] * gain


# ---------- music bed ----------
N = int(TOTAL * SR)
music = np.zeros(N, np.float32)

A2, C3, D3, E3, G2 = 110.0, 130.81, 146.83, 164.81, 98.0
progression = [  # one chord per bar (2 s): Am, F, C, G feel
    ([220.0, 261.63, 329.63], A2),
    ([174.61, 220.0, 261.63], 87.31),
    ([196.0, 261.63, 329.63], C3),
    ([196.0, 246.94, 293.66], G2),
]

DROP_OUT = (23.0, 23.5)   # drums breathe before the signature cut
END = 26.5                # end card: drums stop

beat_count = int(TOTAL / BEAT)
for b in range(beat_count):
    at = b * BEAT
    if DROP_OUT[0] <= at < DROP_OUT[1] or at >= END:
        continue
    intro = at < 3.0
    place(music, kick(0.9), at)
    if b % 2 == 1 and not intro:
        place(music, clap(0.22), at)
    # hats: 8ths in the intro, 16ths in the groove
    steps = 2 if intro else 4
    for s in range(steps):
        if s == 0:
            continue
        place(music, hat(0.035 if s % 2 else 0.06, 0.018), at + s * BEAT / steps)

# bass: syncopated root pattern per bar
for bar in range(int(TOTAL / (4 * BEAT))):
    at = bar * 4 * BEAT
    if at >= END:
        break
    chord, root = progression[bar % 4]
    pattern = [0.0, 0.75, 1.5, 2.0, 2.75, 3.5]
    for p in pattern:
        tt = at + p * BEAT
        if DROP_OUT[0] <= tt < DROP_OUT[1] or tt >= END:
            continue
        place(music, bass_note(root if p != 2.75 else root * 1.5, BEAT * 0.45), tt)

# pad under everything, and a long final chord on the end card
for bar in range(int(TOTAL / (4 * BEAT)) + 1):
    at = bar * 4 * BEAT
    if at >= END:
        break
    chord, _ = progression[bar % 4]
    place(music, pad_chord(chord, 4 * BEAT + 0.3, 0.22), at)
place(music, pad_chord([220.0, 261.63, 329.63, 440.0], TOTAL - END, 0.5), END)

# master: gentle sidechain-ish pump from the kick grid, soft clip, normalize
pump = np.ones(N, np.float32)
for b in range(beat_count):
    at = b * BEAT
    if at >= END or DROP_OUT[0] <= at < DROP_OUT[1]:
        continue
    i = int(at * SR)
    n = int(0.25 * SR)
    j = min(N, i + n)
    pump[i:j] = np.minimum(pump[i:j], 0.55 + 0.45 * (np.arange(j - i) / n))
music *= pump * 0.9 + 0.1
fade = np.ones(N, np.float32)
fo = int(1.5 * SR)
fade[-fo:] = np.linspace(1, 0, fo)
music = np.tanh(music * 0.9) * fade
music /= np.max(np.abs(music)) + 1e-9
music *= 0.89
sf.write(f"{OUT}/music.wav", np.stack([music, music], 1), SR)

# ---------- whoosh (cut transitions) ----------
def whoosh(dur=0.45, lo=300, hi=4000, level=0.8):
    n = int(dur * SR)
    x = t(n)
    noise = rng.standard_normal(n)
    y = np.zeros(n)
    acc = 0.0
    prev = 0.0
    for i in range(n):
        p = x[i] / dur
        fc = lo + (hi - lo) * np.sin(np.pi * p)  # sweep up and back
        a = 1 - np.exp(-2 * np.pi * fc / SR)
        acc += a * (noise[i] - acc)
        y[i] = acc - 0.5 * prev
        prev = acc
    e = np.sin(np.pi * np.clip(x / dur, 0, 1)) ** 2
    y = y * e
    y /= np.max(np.abs(y)) + 1e-9
    # stereo pan sweep L->R
    pan = np.linspace(-0.6, 0.6, n)
    left = y * np.sqrt((1 - pan) / 2)
    right = y * np.sqrt((1 + pan) / 2)
    return np.stack([left, right], 1) * level


sf.write(f"{OUT}/whoosh.wav", whoosh(0.42), SR)
sf.write(f"{OUT}/whoosh_big.wav", whoosh(0.7, 150, 6000, 0.95), SR)

# ---------- riser (into the signature cut) ----------
n = int(1.5 * SR)
x = t(n)
f = 200 * (2 ** (x / 1.5 * 3))
ph = 2 * np.pi * np.cumsum(f) / SR
r = (np.sin(ph) * 0.3 + rng.standard_normal(n) * 0.25 * (x / 1.5)) * (x / 1.5) ** 2
r /= np.max(np.abs(r))
sf.write(f"{OUT}/riser.wav", np.stack([r, r], 1) * 0.7, SR)

# ---------- sub boom (pairs with metal impacts) ----------
n = int(1.6 * SR)
x = t(n)
f = 38 + 60 * np.exp(-x / 0.08)
s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x / 0.6)
s = np.tanh(2 * s) * 0.9
sf.write(f"{OUT}/sub_boom.wav", np.stack([s, s], 1), SR)
print("ok")
