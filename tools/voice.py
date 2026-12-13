"""Kokoro neural voiceover for NEXERA reels (default voice: hm_omega, Indian male, chosen by the owner 13 Dec 2026).
Model files are downloaded once from Hugging Face into ~/.cache/nexera-tts (needs huggingface.co and *.hf.co allowed)."""
import os, pathlib, subprocess
CACHE = pathlib.Path.home() / '.cache' / 'nexera-tts'
FILES = {'kokoro-v1.0.onnx': 'https://huggingface.co/fastrtc/kokoro-onnx/resolve/main/kokoro-v1.0.onnx',
         'voices-v1.0.bin': 'https://huggingface.co/fastrtc/kokoro-onnx/resolve/main/voices-v1.0.bin'}
VOICE, LANG, SPEED = 'hm_omega', 'en-us', 1.05
_k = None
def _ensure():
    CACHE.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        p = CACHE / name
        if not p.exists() or p.stat().st_size < 1_000_000:
            subprocess.run(['curl', '-sL', '--max-time', '900', '-o', str(p) + '.part', url], check=True)
            os.replace(str(p) + '.part', p)
def synth(text, voice=VOICE, speed=SPEED, lang=LANG):
    """Return (float32 samples, sample_rate)."""
    global _k
    if _k is None:
        try:
            from kokoro_onnx import Kokoro
        except ImportError:
            subprocess.run(['pip', 'install', '--break-system-packages', '-q', 'kokoro-onnx', 'soundfile'], check=True)
            from kokoro_onnx import Kokoro
        _ensure()
        _k = Kokoro(str(CACHE / 'kokoro-v1.0.onnx'), str(CACHE / 'voices-v1.0.bin'))
    return _k.create(text, voice=voice, speed=speed, lang=lang)
