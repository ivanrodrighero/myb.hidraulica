"""Narration + marker foley (one sound per stroke) + earshot effects and score -> out/mix.wav"""
import json, os, numpy as np, soundfile as sf
from concurrent.futures import ProcessPoolExecutor
from scipy.signal import butter, sosfilt, resample_poly
from earshot import sounds as S
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; DUR = 30.0; N = int(DUR * SR); B = .5
rng = np.random.default_rng(11); db = lambda x: 10 ** (x / 20)
EV = json.load(open(f'{HERE}/out/events.json'))
def flt(x, lo, hi, n=2):
    k = [lo, hi] if lo and hi else (lo or hi); return sosfilt(butter(n, k, 'bandpass' if lo and hi else 'highpass' if lo else 'lowpass', fs=SR, output='sos'), x, axis=0)
tr = {k: np.zeros((N + SR * 6, 2)) for k in ('vo', 'pen', 'sfx', 'mus')}
def put(track, y, t, g=0., pan=0.):
    if y.ndim == 1: y = np.stack([y, y], 1)
    i = int(round(t * SR)); 
    if i < 0: y = y[-i:]; i = 0
    e = min(len(tr[track]), i + len(y)); a = (pan + 1) * np.pi / 4
    if e > i: tr[track][i:e] += y[:e - i] * db(g) * [np.cos(a) * 1.414, np.sin(a) * 1.414]

# ── felt marker on a glossy board, following the hand speed the picture uses (after the Lemo-Opuscar whiteboard demo, MIT)
_b = {}
def band(n, lo, hi):
    if (lo, hi) not in _b: _b[lo, hi] = flt(rng.standard_normal(SR * 8), lo, hi)
    i = int(rng.integers(0, SR * 8 - n - 1)); return _b[lo, hi][i:i + n]
def marker(d, length, kind, pen):
    d = max(.03, d); n = int(d * SR); u = np.linspace(0, 1, n); v = 1 - .8 * np.cos(2 * np.pi * u) if kind != 'dash' else np.full(n, 1.2)
    a = (v / 1.8) ** .8 * np.minimum(1, u * d / .006) * np.minimum(1, (1 - u) * d / .012); br = {'black': 1., 'orange': 1.12, 'blue': .92}[pen]
    x = (band(n, 2200 * br, 7500 * br) * (.55 + .45 * v / 1.8) + band(n, 500 * br, 1500 * br) * .45) * a
    if kind != 'dash' and length > 160 and rng.random() < .22:
        s0 = rng.uniform(.15, .5) * d; m = int(min(d - s0, rng.uniform(.06, .13)) * SR); ts = np.arange(m) / SR
        f = rng.uniform(1500, 2300) * br * (1 + .03 * np.sin(2 * np.pi * 10 * ts)); i = int(s0 * SR); q = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * np.linspace(0, 1, m)) ** 1.5 * .22; x[i:i + m] += q[:len(x) - i]
    return x * .32
for e in EV:
    if e['type'] in ('stroke', 'write', 'dash'): put('pen', marker(e['dur'], e['len'], e['type'], e['pen']), e['t'], -2 if e['type'] == 'write' else 0, e['pan'])
    elif e['type'] == 'tap': put('pen', flt(rng.standard_normal(1400), 1800, 6000) * np.exp(-np.arange(1400) / 190) * .3, e['t'], 0, e['pan'])

# ── earshot cues
C = []
def cue(track, t, sid, g, pan=0., seed=0, align='start', cut=None, fade=(0, .06), rate=1., **kw): C.append((track, t, sid, g, pan, seed, align, cut, fade, rate, tuple(sorted(kw.items()))))
def note(t, inst, p, g, pan=0., cut=None): cue('mus', t + rng.uniform(0, .006), 'note/' + inst, g + rng.uniform(-1, 1), pan, cut=cut, fade=(0, .12), pitch=p)
for e in EV:
    t, ty = e['t'], e['type']
    if ty == 'magnet': cue('sfx', t, 'tick/metal', -13, .1, 1, 'peak', rate=.75); cue('sfx', t, 'tick/wood', -9 + 3 * e['big'], .1, 2, 'peak', rate=.55)
    elif ty == 'snap': cue('sfx', t, 'tick/wood', -5, .2, 3, 'peak', rate=1.2); cue('sfx', t + .4, 'tick/wood', -12, .4, 1, 'peak', rate=.6)
    elif ty == 'drip': n = int(.16 * SR); q = np.arange(n) / SR; put('sfx', np.sin(2 * np.pi * np.cumsum(620 + 60 * (e['k'] % 3) + 900 * (q / .16) ** 1.6) / SR) * np.exp(-q / .035) * np.minimum(1, q / .003) * .22, t, 0, -.1)
    elif ty == 'ratchet': cue('sfx', t, 'dial/click', -8, .25, e['k'] % 3, 'peak'); cue('sfx', t, 'tick/metal', -17, .25, 1, 'peak', rate=.6)
    elif ty == 'press': n = int(e['dur'] * SR); u = np.linspace(0, 1, n); put('sfx', band(n, 120, 700) * np.sin(np.pi * u) ** 2 * .2, t); cue('sfx', t + e['dur'], 'tick/wood', -7, 0, 2, 'peak', rate=.5)
    elif ty == 'tick': cue('sfx', t, 'tick/key', -9, .15, e['k'] % 3, 'peak')
    elif ty == 'move': cue('sfx', t + e['dur'] * .5, 'whoosh/sweep', -17, 0, 0, 'peak', cut=1.2, fade=(.05, .3))
    elif ty == 'slide': x = band(int(e['dur'] * SR), 300, 1800) * np.sin(np.pi * np.linspace(0, 1, int(e['dur'] * SR))) ** 2; put('sfx', x * .16, t)
    elif ty == 'melt': [cue('sfx', t + j * .13, 'note/vibraphone', -15 + j, -.3 + j * .1, pitch=p, cut=1.4, fade=(0, .6)) for j, p in enumerate(['F4', 'A4', 'C5', 'E5', 'G5', 'C6'])]
    elif ty == 'erase': n = int(e['dur'] * SR); x = (band(n, 250, 2600) * .7 + band(n, 2500, 6000) * .2) * (.5 + .5 * np.abs(np.sin(np.pi * np.linspace(0, 5, n)))) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 2500); put('sfx', x * .32, t)
    elif ty == 'cool': n = int(1.1 * SR); put('sfx', band(n, 3000, 9000) * np.exp(-np.arange(n) / SR / .3) * .05, t)   # last breath of heat
cue('sfx', 16.0, 'lock/latch', -8, .2, 0, 'peak')

# ── score, 120 bpm: a layer joins at each step; it thins out inside the magnifier; full again when the seam goes
CH = {'C': ('C2', 'G2', ['E4', 'G4', 'D5']), 'Am': ('A2', 'E2', ['E4', 'G4', 'C5']), 'F': ('F2', 'C2', ['F4', 'A4', 'C5']), 'G': ('G2', 'D2', ['D4', 'G4', 'B4']), 'Em': ('E2', 'B2', ['E4', 'G4', 'B4'])}
def bar(t0, ch, lay, beats=4):
    r, f, v = CH[ch]
    for b in np.arange(0, beats, .5):
        t = t0 + b * B; k = int(b * 2)
        if 'm' in lay: note(t, 'marimba', v[[0, 1, 2, 1, 0, 2, 1, 2][k % 8]], -15 - (2 if k % 2 else 0), .25)
        if 'b' in lay and b in (0, 1.5, 2, 3.5): note(t, 'upright_bass', r if b in (0, 1.5) else f, -8 - (4 if b % 1 else 0), 0, .42)
        if 'w' in lay and k % 4 == 2: cue('mus', t, 'note/wood_block', -21, -.3, pitch='G5')
        if 's' in lay: cue('mus', t, 'shaker/tick', -23 + (4 if k % 4 == 2 else 0), .4, k % 4)
        if 'g' in lay and b in (.5, 2.5): [note(t + j * .018, 'nylon_guitar', p, -17 - j, -.35, .5) for j, p in enumerate(v)]
for i, (ch, lay) in enumerate([('C', 'm'), ('Am', 'm'), ('F', 'mb'), ('G', 'mb'), ('C', 'mbw'), ('Am', 'mbws'), ('F', 'mbws'), ('G', 'mbws')][:8]): bar(i * 2., ch, lay)
for i, p in enumerate(['E5', 'B4', 'G4', 'B4', 'C5', 'E5', 'G5', 'B5', 'A4', 'C5', 'F5', 'A5', 'B4', 'D5', 'G5', 'B5']): note(16.5 + i * .5, 'vibraphone', p, -17, -.3 + .6 * (i % 2))
[note(16.5 + i * 2, 'upright_bass', p, -10) for i, p in enumerate(['A2', 'E2', 'F2', 'G2'])]
bar(24.5, 'F', 'mb'); bar(26.5, 'G', 'mbwsg', 4)
for t0, g in ((28.5, 0), (29.3, -3)): note(t0, 'upright_bass', 'C2', -7 + g); [note(t0 + j * .03, 'nylon_guitar', p, -14 + g, -.3) for j, p in enumerate(['C4', 'E4', 'G4', 'C5'])]
for j, p in enumerate(['C5', 'E5', 'G5', 'C6']): note(28.95 + j * .09, 'marimba', p, -12, .2)
note(29.3, 'vibraphone', 'C6', -15, .1)

def take(job):
    sid, seed, kw = job; y, m = S.render(sid, seed=seed, **dict(kw)); return y if y.ndim == 2 else np.stack([y, y], 1), bool(m['checks']['ok'])
def main():
    jobs = sorted({(c[2], c[5], c[10]) for c in C}, key=str)
    with ProcessPoolExecutor(3) as ex: res = dict(zip(jobs, ex.map(take, jobs, chunksize=2)))
    print('not clean:', [j for j in jobs if not res[j][1]])
    for track, t, sid, g, pan, seed, align, cut, fade, rate, kw in C:
        y = res[sid, seed, kw][0].copy()
        if rate != 1: x = np.arange(int(len(y) / rate)) * rate; y = np.stack([np.interp(x, np.arange(len(y)), y[:, i]) for i in (0, 1)], 1)
        pk = np.abs(y).max(1).argmax() / SR if align == 'peak' else 0
        if cut: y = y[:int(cut * SR)]; b = min(len(y), int(fade[1] * SR)); y[-b:] *= np.linspace(1, 0, b)[:, None]
        a = int(fade[0] * SR); y[:a] *= np.linspace(0, 1, a)[:len(y), None] ** 2
        put(track, y, t - pk, g, pan)
    # narration: high-pass, gentle compression, a touch of presence
    vo = np.zeros(N + SR * 6)
    for e in EV:
        if e['type'] == 'vo': y, sr = sf.read(f"{HERE}/voz/{e['id']}.wav"); y = resample_poly(y, 2, 1); i = int(e['t'] * SR); vo[i:i + len(y)] += y
    vo = flt(vo, 80, None); vo = vo + .25 * flt(vo, 2500, 6000); env = np.sqrt(np.convolve(vo ** 2, np.ones(1200) / 1200, 'same')); ref = np.percentile(env[env > .01], 75); vo *= (np.maximum(env, ref * .25) / ref) ** -.35
    tr['vo'][:] = vo[:, None]
    t = {k: v[:N] for k, v in tr.items()}; rms = lambda x: np.sqrt(np.mean(x[np.abs(x).max(1) > 2e-3] ** 2))
    base = rms(t['vo']); on = np.convolve((np.abs(t['vo'][:, 0]) > .02).astype(float), np.ones(9600) / 9600, 'same').clip(0, .5) * 2
    t['mus'] = t['mus'] * (base / rms(t['mus'])) * db(-7) * (1 - .6 * on)[:, None]      # the score steps back while she speaks
    t['pen'] = t['pen'] * (base / rms(t['pen'])) * db(-13); t['sfx'] = t['sfx'] * (base / rms(t['sfx'])) * db(-9) * (1 - .3 * on)[:, None]
    mix = flt(sum(t.values()), 32, None); mix *= .8 / np.abs(mix).max(); mix[-7200:] *= np.linspace(1, 0, 7200)[:, None]
    sf.write(f'{HERE}/out/mix.wav', mix, SR, subtype='PCM_24')
    sp = on > .9
    print('level while speaking (dB):', {k: round(20 * np.log10(np.sqrt((v[sp] ** 2).mean()) / np.sqrt((t['vo'][sp] ** 2).mean()) + 1e-9), 1) for k, v in t.items()}); print(len(C), 'cues', len(jobs), 'takes')
if __name__ == '__main__': main()
