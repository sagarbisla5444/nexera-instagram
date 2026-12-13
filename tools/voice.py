"""Voiceover for NEXERA reels.
Default: Sarvam AI Bulbul v3, speaker "aditya" (Indian male, Hinglish), chosen by the owner on 13 Dec 2026.
Key: env SARVAM_API_KEY, or the file ~/.config/nexera/sarvam_key. NEVER commit the key to this repo (it is public).
Write `say` lines in Hinglish: Hindi in Devanagari, English terms (TDS, advance tax, GST, ITR, FD) in English letters.
"""
import os, io, json, base64, urllib.request, pathlib, subprocess
SPEAKER, MODEL, LANG, PACE = 'aditya', 'bulbul:v3', 'hi-IN', 1.2
def _key():
    k = os.environ.get('SARVAM_API_KEY')
    if not k:
        p = pathlib.Path.home() / '.config' / 'nexera' / 'sarvam_key'
        if p.exists(): k = p.read_text().strip()
    if not k:
        raise SystemExit('No Sarvam key: set SARVAM_API_KEY (Claude Code environment variable). Do not post a reel without voice; tell the owner.')
    return k
def synth(text, voice=SPEAKER, speed=PACE, lang=LANG, backend='sarvam', model=MODEL):
    """Return (float32 samples, sample_rate)."""
    import soundfile as sf
    body = {'text': text, 'target_language_code': lang, 'speaker': voice, 'model': model, 'pace': speed, 'speech_sample_rate': 24000}
    req = urllib.request.Request('https://api.sarvam.ai/text-to-speech', data=json.dumps(body).encode(),
                                 headers={'api-subscription-key': _key(), 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r: res = json.load(r)
    except urllib.error.HTTPError as e:
        raise SystemExit(f'Sarvam error {e.code}: {e.read().decode()[:300]}')
    import numpy as np
    parts = [sf.read(io.BytesIO(base64.b64decode(a)), dtype='float32') for a in res['audios']]
    sr = parts[0][1]
    return np.concatenate([p[0] if p[0].ndim == 1 else p[0].mean(axis=1) for p in parts]), sr
