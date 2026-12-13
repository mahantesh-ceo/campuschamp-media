"""Line by Line sound: a self-made music bed and sound effects, mixed under the voices.

Usage: python3 engine/sound.py <mix.json> <out.wav>
mix.json: {duration, voices: [{file, at}], sfx: [{t, name, gain?, dur?}]}   (written by render.mjs)

Everything here is synthesised from sine waves and noise (no downloaded audio):
- music: a slow, warm pad (detuned sines, soft attack) over a calm four-chord loop, with a few sparse
  glass-like notes; it ducks under the voices.
- effects: brass shop bell, two-note notebook chime, soft title chime, amber tick, bubble pop, rolling
  shutter, chalk, keyboard keys and Enter, paper slide, whoosh, finger tap.
"""
import json
import subprocess
import sys
import wave

import numpy as np

SR = 48000
RNG = np.random.default_rng(7)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env_ad(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))


def bandpass(x, lo, hi):
    """FFT band-pass with soft edges (fine for short effects and for the bed's air)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, len(x))


def noise(n):
    return RNG.standard_normal(n)


# ---------- effects ----------
def bell():  # small brass shop bell, struck twice as the door swings
    n = int(SR * 2.2)
    out = np.zeros(n)
    for start, amp in ((0, 1.0), (0.17, 0.6)):
        s = int(start * SR)
        t = np.arange(n - s) / SR
        tone = sum(a * np.sin(2 * np.pi * 1318 * r * t + p) * np.exp(-t * d)
                   for r, a, d, p in ((1, 1, 2.4, 0), (2.32, 0.5, 3.5, 1), (4.25, 0.3, 6, 2), (5.4, 0.18, 9, 0.5), (6.63, 0.12, 11, 1.4)))
        out[s:] += amp * tone * np.minimum(1, t / 0.002)
    return out * 0.32


def chime(notes=(88, 95), gap=0.16, dec=1.6):  # two soft glassy notes (notebook card)
    n = int(SR * (gap * len(notes) + dec * 1.6))
    out = np.zeros(n)
    for i, m in enumerate(notes):
        s = int(i * gap * SR)
        t = np.arange(n - s) / SR
        f = hz(m)
        out[s:] += (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2.01 * f * t) + 0.08 * np.sin(2 * np.pi * 3.98 * f * t)) * np.exp(-t / dec * 1.3) * np.minimum(1, t / 0.004)
    return out * 0.22


def title_chime():
    return chime((81, 88, 93), 0.11, 2.4) * 0.9


def tick():  # the amber reader's quiet tick
    n = int(SR * 0.12)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 90) + 0.5 * np.sin(2 * np.pi * 1150 * t) * np.exp(-t * 60)) * 0.28


def pop():  # soap-bubble pop: a quick upward blip
    n = int(SR * 0.14)
    t = np.arange(n) / SR
    f = 500 + 2200 * t / 0.14
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38) * 0.3


def shutter(dur=1.7):  # rolling shutter going up: ratcheting metal
    n = int(SR * dur)
    t = np.arange(n) / SR
    rate = 22 + 8 * t / dur
    clicks = (np.sin(2 * np.pi * np.cumsum(rate) / SR) > 0.6).astype(float)
    x = bandpass(noise(n), 400, 3800) * (0.35 + 0.65 * clicks)
    x += 0.4 * bandpass(noise(n), 120, 400)
    e = np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.25)
    return x / np.max(np.abs(x)) * e * 0.22


def chalk(dur=0.8):  # chalk on slate: bursts of gritty band-limited noise
    n = int(SR * dur)
    t = np.arange(n) / SR
    am = np.clip(np.sin(2 * np.pi * 5.5 * t + 3 * np.sin(2 * np.pi * 1.3 * t)), 0, 1) ** 0.6
    x = bandpass(noise(n), 1800, 7000) * am * (0.6 + 0.4 * (RNG.random(n) > 0.97))
    e = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.06)
    return x / (np.max(np.abs(x)) + 1e-9) * e * 0.09


def key(heavy=False):
    n = int(SR * (0.09 if not heavy else 0.16))
    t = np.arange(n) / SR
    x = bandpass(noise(n), 900 if not heavy else 300, 5000) * np.exp(-t * (70 if not heavy else 35))
    x += (0.6 if heavy else 0.3) * np.sin(2 * np.pi * (180 if heavy else 320) * t) * np.exp(-t * 45)
    return x / np.max(np.abs(x)) * (0.16 if not heavy else 0.26)


def paper(dur=0.5):
    n = int(SR * dur)
    t = np.arange(n) / SR
    x = bandpass(noise(n), 1200, 9000) * np.sin(np.pi * t / dur) ** 1.5
    return x / np.max(np.abs(x)) * 0.1


def whoosh(dur=0.7):
    n = int(SR * dur)
    t = np.arange(n) / SR
    x = noise(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    x = np.fft.irfft(X / (1 + (f / 1800) ** 2), n)
    e = np.sin(np.pi * t / dur) ** 2
    return x / np.max(np.abs(x)) * e * 0.12


def tap():
    n = int(SR * 0.12)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 210 * t) * np.exp(-t * 50) + 0.3 * bandpass(noise(n), 500, 3000) * np.exp(-t * 80)) * 0.3


def low():  # soft low tone under a red message: two gentle falling notes, calm, never alarming
    return chime((64, 59), 0.16, 1.1) * 0.9


def blink():  # the cursor's tiny electrical hum (very quiet)
    n = int(SR * 0.05)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * 900 * t) * np.exp(-t * 80) * 0.04


SFX = {"bell": bell, "chime": chime, "title": title_chime, "tick": tick, "pop": pop, "shutter": shutter, "chalk": chalk,
       "key": key, "enter": lambda **k: key(True), "paper": paper, "whoosh": whoosh, "tap": tap, "blink": blink, "low": low}


# ---------- music bed ----------
def music(dur):
    n = int(SR * dur)
    t = np.arange(n) / SR
    out = np.zeros(n)
    bar = 60 / 64 * 4  # 64 bpm, 4 beats: a slow ~3.75 s bar; each chord lasts two bars
    # Dmaj9 - Bm7(add11) - Gmaj7 - A6sus: warm and unresolved, never sad
    chords = [[50, 57, 64, 66, 69, 76], [47, 54, 62, 64, 66, 73], [43, 50, 59, 62, 66, 74], [45, 52, 57, 62, 64, 71]]
    span = bar * 2
    for i in range(int(dur / span) + 2):
        c = chords[i % 4]
        s = int(i * span * SR)
        e = min(n, int((i + 1) * span * SR + 2.5 * SR))
        if s >= n:
            break
        tt = np.arange(e - s) / SR
        a = np.minimum(1, tt / 1.6) * np.minimum(1, np.maximum(0, (span + 2.5 - tt)) / 2.5)
        for j, m in enumerate(c):
            f = hz(m)
            amp = 0.045 if j else 0.06
            for det in (-0.12, 0.12):  # two slightly detuned voices: chorus warmth
                out[s:e] += amp * a * np.sin(2 * np.pi * f * (1 + det / 100) * tt + j + det) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.21 * tt + j))
    # a few sparse glass notes from the chord (quiet, like light catching)
    for i in range(int(dur / (span / 2))):
        if RNG.random() < 0.45:
            continue
        c = chords[int(i * span / 2 / span) % 4]
        m = c[RNG.integers(2, len(c))] + 12
        s = int((i * span / 2 + RNG.random() * 0.6) * SR)
        if s >= n:
            break
        e = min(n, s + int(3 * SR))
        tt = np.arange(e - s) / SR
        out[s:e] += 0.03 * np.sin(2 * np.pi * hz(m) * tt) * np.exp(-tt * 1.4) * np.minimum(1, tt / 0.01)
    # air: soft band-limited noise that breathes slowly
    air = bandpass(noise(n), 300, 2500)
    air = air / np.max(np.abs(air)) * 0.012 * (0.6 + 0.4 * np.sin(2 * np.pi * t / 11))
    out += air
    f = int(3 * SR)
    out[:f] *= np.linspace(0, 1, f)
    out[-f:] *= np.linspace(1, 0, f)
    return out


def music_bright(dur, bpm=116):
    """Upbeat explainer bed: four-on-the-floor kick, offbeat shaker, clap on 2 and 4, pulsing bass,
    a bright marimba-like 16th arpeggio and a light saw pad. D - A - Bm - G, one chord per bar."""
    n = int(SR * dur)
    out = np.zeros(n)
    beat = 60 / bpm
    bar = beat * 4
    chords = [[62, 66, 69, 74], [61, 64, 69, 73], [59, 62, 66, 71], [59, 62, 67, 71]]
    roots = [38, 45, 35, 43]

    def add(x, at, g=1.0):
        s = int(at * SR)
        if s >= n:
            return
        e = min(n, s + len(x))
        out[s:e] += g * x[: e - s]

    def kick():
        m = int(0.32 * SR); tt = np.arange(m) / SR
        f = 45 + 95 * np.exp(-tt * 28)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)

    def clap():
        m = int(0.22 * SR); tt = np.arange(m) / SR
        x = bandpass(noise(m), 900, 4200)
        x = x / (np.max(np.abs(x)) + 1e-9)
        return x * np.exp(-tt * 22)

    def shaker():
        m = int(0.06 * SR); tt = np.arange(m) / SR
        x = bandpass(noise(m), 6000, 12000)
        x = x / (np.max(np.abs(x)) + 1e-9)
        return x * np.minimum(1, tt / 0.004) * np.exp(-tt * 70)

    def mallet(m, d=0.32):
        k = int(d * 2.5 * SR); tt = np.arange(k) / SR; f = hz(m)
        x = np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 3.93 * tt) * np.exp(-tt * 30) + 0.12 * np.sin(2 * np.pi * f * 2 * tt)
        return x * np.minimum(1, tt / 0.002) * np.exp(-tt / d * 2.2)

    def bassn(m, d):
        k = int(d * SR); tt = np.arange(k) / SR; f = hz(m)
        x = sum(np.sin(2 * np.pi * f * h * tt) / h ** 1.6 for h in (1, 2, 3, 4))
        return x * np.minimum(1, tt / 0.005) * np.exp(-tt * 5)

    K, C, S = kick(), clap(), shaker()
    nbars = int(dur / bar) + 1
    arp = [0, 2, 1, 3, 2, 1, 3, 2]
    for b in range(nbars):
        t0 = b * bar
        ci = b % 4
        intro = b < 2
        for q in range(4):
            if not intro:
                add(K, t0 + q * beat, 0.55)
            if q in (1, 3) and not intro:
                add(C, t0 + q * beat, 0.12)
            add(S, t0 + q * beat + beat / 2, 0.07 if not intro else 0.04)
            add(S, t0 + q * beat + beat * 0.75, 0.035)
            if not intro:
                for h in (0, 0.5):
                    add(bassn(roots[ci], beat * 0.45), t0 + q * beat + h * beat, 0.2)
        for i in range(16):
            m = chords[ci][arp[i % 8]] + (12 if (i // 8) % 2 and b % 2 else 0)
            add(mallet(m), t0 + i * beat / 4, 0.075 if i % 4 == 0 else 0.05)
        # light saw pad on the chord (low level, bright air)
        k = int(bar * SR); tt = np.arange(k) / SR
        pad = np.zeros(k)
        for m in chords[ci]:
            f = hz(m - 12)
            for h in range(1, 6):
                pad += np.sin(2 * np.pi * f * h * tt * (1.002 if h % 2 else 0.998)) / h
        pad *= np.minimum(1, tt / 0.08) * np.minimum(1, (bar - tt) / 0.1)
        add(bandpass(pad, 200, 3000), t0, 0.012)
    f = int(1.0 * SR)
    out[:f] *= np.linspace(0, 1, f)
    f = int(2.5 * SR)
    out[-f:] *= np.linspace(1, 0, f)
    return out


def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def smooth_env(x, att, rel):
    """Peak follower at a coarse rate (fast enough in numpy): attack/release in seconds."""
    hop = 480
    m = np.abs(x[: len(x) // hop * hop]).reshape(-1, hop).max(axis=1)
    out = np.zeros_like(m)
    a, r = np.exp(-hop / SR / att), np.exp(-hop / SR / rel)
    v = 0.0
    for i, s in enumerate(m):
        v = a * v + (1 - a) * s if s > v else r * v + (1 - r) * s
        out[i] = v
    e = np.repeat(out, hop)
    return np.pad(e, (0, len(x) - len(e)), mode="edge")


def main():
    spec = json.load(open(sys.argv[1]))
    out_path = sys.argv[2]
    dur = spec["duration"] + 0.5
    n = int(SR * dur)
    voice = np.zeros(n)
    for v in spec["voices"]:
        x = load(v["file"])
        s = int(v["at"] * SR)
        e = min(n, s + len(x))
        voice[s:e] += x[: e - s]
    fx = np.zeros(n)
    for ev in spec["sfx"]:
        fn = SFX[ev["name"]]
        x = fn(dur=ev["dur"]) if "dur" in ev and ev["name"] in ("shutter", "chalk", "paper", "whoosh") else fn()
        s = int(ev["t"] * SR)
        e = min(n, s + len(x))
        if s < n:
            fx[s:e] += x[: e - s] * ev.get("gain", 1.0)
    import os
    bright = spec.get("music", os.environ.get("MUSIC", "calm")) == "bright"
    bed = music_bright(dur) if bright else music(dur)
    duck = smooth_env(voice, 0.05, 0.6 if not bright else 0.35)
    duck = np.clip(duck / 0.25, 0, 1)
    bed *= (0.55 * (1 - 0.45 * duck)) if not bright else (0.9 * (1 - 0.5 * duck))  # quiet, and quieter still under speech
    mix = voice + fx + bed
    stereo = np.stack([mix + 0.02 * np.roll(bed, 240), mix - 0.02 * np.roll(bed, 240)], axis=1)
    peak = np.max(np.abs(stereo))
    if peak > 0.98:
        stereo *= 0.98 / peak
    tmp = out_path + ".raw.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((stereo * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), out_path], check=True)
    print(f"sound: {len(spec['voices'])} voice clips, {len(spec['sfx'])} effects, music bed, {dur:.1f}s")


if __name__ == "__main__":
    main()
