"""Original background loop generator (royalty-free, fully owned).
Usage: python3 music.py out.wav seconds [transition_times...] [--preset sunny|breeze|bounce|warm|focus]"""
import sys, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
# Presets: same instrumentation/vibe, different key, tempo, chord order and arpeggio.
C_, G_, AM, F_ = [48, 55, 59, 62, 64], [43, 50, 57, 59, 62], [45, 52, 55, 59, 64], [41, 48, 55, 57, 64]
PRESETS = {
    "sunny":  dict(bpm=104, key=0,  prog=[C_, G_, AM, F_], pat=[2, 3, 4, 3, 1, 3, 4, 2], seed=3),
    "breeze": dict(bpm=98,  key=2,  prog=[AM, F_, C_, G_], pat=[1, 2, 3, 4, 3, 2, 4, 3], seed=5),
    "bounce": dict(bpm=112, key=-3, prog=[C_, AM, F_, G_], pat=[4, 2, 3, 2, 4, 2, 3, 1], seed=8),
    "warm":   dict(bpm=100, key=3,  prog=[F_, C_, G_, AM], pat=[2, 4, 3, 4, 1, 4, 3, 2], seed=11),
    "focus":  dict(bpm=96,  key=-2, prog=[AM, G_, F_, G_], pat=[1, 3, 2, 4, 1, 3, 2, 4], seed=13),
}
args = sys.argv[1:]
preset = "sunny"
if "--preset" in args:
    i = args.index("--preset"); preset = args[i + 1]; del args[i:i + 2]
P = PRESETS[preset]
out, dur = args[0], float(args[1])
trans = [float(x) for x in args[2:]]
BPM = P["bpm"]; beat = 60 / BPM; bar = 4 * beat
N = int(SR * dur); t = np.arange(N) / SR
mix = np.zeros((N, 2))

def midi(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N: return
    s = sig[: N - i] * gain
    mix[i:i + len(s), 0] += s * (1 - pan) ** 0.5 * 0.71 * 1.41
    mix[i:i + len(s), 1] += s * (1 + pan) ** 0.5 * 0.71 * 1.41
def env(n, a, d):
    e = np.exp(-np.arange(n) / (d * SR)); k = int(a * SR)
    if k: e[:k] *= np.linspace(0, 1, k)
    return e

# I - V - vi - IV in C (warm voicings, with 7ths/9ths)
prog = [[m + P["key"] for m in c] for c in P["prog"]]
nb = int(np.ceil(dur / bar)) + 1
for b in range(nb):
    ch = prog[b % 4]; st = b * bar; n = int(bar * SR) + int(0.3 * SR); tt = np.arange(n) / SR
    # pad: detuned saws, low-passed, slow attack
    pad = np.zeros(n)
    for m in ch[1:]:
        for det in (-0.08, 0.08):
            f = midi(m + det)
            pad += 2 * ((tt * f) % 1) - 1
    pad = lp(pad, 1400) * env(n, 0.25, 3.0) * np.r_[np.ones(n - int(0.3*SR)), np.linspace(1, 0, int(0.3*SR))]
    add(pad / 8, st, 0.16)
    # bass on beats 1 and 3 (and an 8th pickup)
    for k, off in enumerate([0, 2 * beat, 3.5 * beat]):
        bn = int((beat * (1.6 if k < 2 else 0.45)) * SR); bt = np.arange(bn) / SR
        f = midi(ch[0] - 12 + (7 if k == 2 else 0))
        bs = np.tanh(1.6 * np.sin(2 * np.pi * f * bt)) * env(bn, 0.005, 0.5)
        add(lp(bs, 600), st + off, 0.42)
    # pluck arpeggio, 8th notes
    pat = P["pat"]
    for k, p in enumerate(pat):
        pn = int(0.4 * SR); pt = np.arange(pn) / SR; f = midi(ch[p] + 12)
        tri = 2 * np.abs(2 * ((pt * f) % 1) - 1) - 1
        add(lp(tri, 3500) * env(pn, 0.003, 0.12), st + k * beat / 2, 0.11, pan=0.35 if k % 2 else -0.35)

# drums
rng = np.random.default_rng(P["seed"])
def kick():
    n = int(0.35 * SR); tt = np.arange(n) / SR
    f = 50 + 90 * np.exp(-tt * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(n, 0.001, 0.12)
def snare():
    n = int(0.25 * SR); nz = bp(rng.standard_normal(n), 900, 6000) * env(n, 0.001, 0.07)
    tone = np.sin(2 * np.pi * 190 * np.arange(n) / SR) * env(n, 0.001, 0.04)
    return nz * 0.8 + tone * 0.5
def hat(open_=False):
    n = int((0.18 if open_ else 0.05) * SR)
    h = hp(rng.standard_normal(n + 256), 7000)[256:] * env(n, 0.002, 0.06 if open_ else 0.015)
    return h
nbeats = int(dur / beat) + 2
for i in range(nbeats):
    st = i * beat
    if i % 4 in (0, 2) or (i % 8 == 7): add(kick(), st if i % 8 != 7 else st + beat / 2, 0.75)
    if i % 4 in (1, 3): add(snare(), st, 0.32)
    add(hat(), st, 0.05, -0.2); add(hat(i % 4 == 3), st + beat / 2, 0.045, 0.2)

# whoosh risers into each scene transition
for tr in trans:
    rn = int(0.7 * SR); s = max(0, tr - 0.7)
    nz = rng.standard_normal(rn); sweep = np.linspace(0, 1, rn) ** 2
    w = np.zeros(rn)
    for j in range(0, rn, 512):  # moving band-pass
        seg = nz[j:j + 512]; fc = 800 + 7000 * sweep[j]
        w[j:j + len(seg)] = bp(seg, fc * 0.7, min(fc * 1.3, SR / 2 - 100))
    add(w * sweep, s, 0.22)

# master: gentle glue, fades, normalize
mix = np.tanh(mix * 1.2)
fi, fo = int(0.15 * SR), int(1.0 * SR)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]; mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = mix / np.max(np.abs(mix)) * 0.85
wavfile.write(out, SR, (mix * 32767).astype(np.int16))
print("wrote", out)
