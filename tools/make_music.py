"""Generate a soft, royalty-free instrumental bed (warm pads + light pulse), so reels are not silent.
Usage: python3 make_music.py out.m4a seconds [seed]
Original synthesized audio: no copyright issues."""
import sys, numpy as np, subprocess, random
out, secs = sys.argv[1], float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
random.seed(seed); sr = 44100; n = int(sr * secs); t = np.arange(n) / sr
roots = [57, 53, 60, 55]  # A, F, C, G progression (midi)
random.shuffle(roots)
bpm = 96; beat = 60 / bpm; bar = beat * 4
y = np.zeros(n)
def f(m): return 440 * 2 ** ((m - 69) / 12)
for i in range(int(secs / bar) + 1):
    r = roots[i % 4]; s = int(i * bar * sr); e = min(n, int((i + 1) * bar * sr))
    if s >= n: break
    tt = t[s:e] - t[s]; env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar - tt) / 0.4)
    for k, iv in enumerate([0, 7, 12, 16, 19]):
        y[s:e] += 0.06 / (1 + k * 0.4) * np.sin(2 * np.pi * f(r + iv) * tt) * env
    for b in range(4):
        bs = s + int(b * beat * sr); be = min(n, bs + int(0.25 * sr))
        if bs >= n: break
        bt = t[bs:be] - t[bs]
        y[bs:be] += 0.05 * np.sin(2 * np.pi * f(r + 24 + (b % 2) * 7) * bt) * np.exp(-bt * 14)
y = y / np.max(np.abs(y)) * 0.8
pcm = (y * 32767).astype(np.int16).tobytes()
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-c:a','aac','-b:a','128k',out], input=pcm, check=True)
print('ok', out)
