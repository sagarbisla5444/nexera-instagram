"""Render a NEXERA reel from a JSON spec.
Usage: python3 make_reel.py spec.json out.mp4 [--preview preview.jpg]
Spec: {"scenes":[{"seconds":4,"kicker":"..","title":"..","pills":[..],"tag":"..","card":"text with **bold**","cta":"..","small":"..","number":"1"}]}
The first scene is the hook: it is fully visible at frame 0 (no fade-in) so the cover and first second read instantly.
Optional per-scene "instant": true shows the whole scene from its first frame (use on a hook with a bill). Optional "bill": {"head":[name,sub],"rows":[[label,value,key,okTick]],"only":[keys],"marks":[keys],"ok":bool}; optional "timer": N counts down on the bill.
Optional "music": path to an audio file (royalty-free only) or "auto" (generated to the right length; "music_seed" picks the variation).
Optional per-scene "say": Hinglish narration (Sarvam Bulbul v3, voice aditya). Scene length then follows the spoken line.
Write "say" in Hinglish: Hindi in Devanagari, English terms in English letters.
"""
import sys, json, asyncio, subprocess, os, pathlib
from playwright.async_api import async_playwright
HERE = pathlib.Path(__file__).resolve().parent
spec_path, out = sys.argv[1], sys.argv[2]
preview = sys.argv[sys.argv.index('--preview')+1] if '--preview' in sys.argv else None
spec = json.load(open(spec_path))
FPS = 30
LEAD, TAIL = 0.15, 0.45   # silence before / after each spoken line
voice_wav = None
if any(sc.get('say') for sc in spec['scenes']):
    sys.path.insert(0, str(HERE))
    import numpy as np, soundfile as sf
    from voice import synth
    clips, sr = [], 24000
    for sc in spec['scenes']:
        if sc.get('say'):
            a, sr = synth(sc['say'], voice=spec.get('voice', 'aditya'), speed=spec.get('speed', 1.2))
            sc['seconds'] = round(max(sc.get('min_seconds', 2.5), LEAD + len(a) / sr + TAIL), 2)
            clips.append(a)
        else:
            clips.append(None)
    total_s = sum(sc['seconds'] for sc in spec['scenes'])
    track = np.zeros(int((total_s + 0.5) * sr), dtype=np.float32)
    t = 0.0
    for sc, a in zip(spec['scenes'], clips):
        if a is not None:
            i = int((t + LEAD) * sr); track[i:i + len(a)] += a[:len(track) - i]
        t += sc['seconds']
    voice_wav = out + '.voice.wav'
    sf.write(voice_wav, track, sr)
    print('voice', round(total_s, 1), 's')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://' + str(HERE / 'reel_template.html'))
        total = await pg.evaluate(f'build({json.dumps(spec)})')
        await pg.wait_for_timeout(400)
        if preview:
            from PIL import Image
            import io
            ims = []
            t = 0
            for sc in spec['scenes']:
                t += sc['seconds']
                await pg.evaluate(f'render({t - 0.6})')
                ims.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg', quality=85))).resize((540, 960)))
            W = Image.new('RGB', (540 * len(ims), 960))
            for i, im in enumerate(ims): W.paste(im, (i * 540, 0))
            W.save(preview, quality=85)
        tmp = out + '.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
            '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',tmp], stdin=subprocess.PIPE)
        for f in range(int(total * FPS)):
            await pg.evaluate(f'render({f / FPS})')
            ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close()
        if ff.wait() != 0: sys.exit('ffmpeg failed')
        await b.close()
    music = spec.get('music')
    if music == 'auto':
        music = out + '.music.m4a'
        subprocess.run([sys.executable, str(HERE / 'make_music.py'), music, str(total + 1), str(spec.get('music_seed', 1))], check=True)
    if voice_wav:
        tmp2 = out + '.tmp2.mp4'
        if music:
            fc = (f'[1:a]volume=0.8[v];[2:a]volume=0.13,afade=t=in:d=0.5,afade=t=out:st={total-1.5}:d=1.5[m];'
                  f'[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]')
            cmd = ['ffmpeg','-y','-loglevel','error','-i',tmp,'-i',voice_wav,'-i',music,'-filter_complex',fc,'-map','0:v','-map','[a]']
        else:
            cmd = ['ffmpeg','-y','-loglevel','error','-i',tmp,'-i',voice_wav,'-map','0:v','-map','1:a']
        r = subprocess.run(cmd + ['-c:v','copy','-c:a','aac','-b:a','160k','-t',str(total),tmp2])
        if r.returncode != 0: sys.exit('voice mux failed')
        os.replace(tmp2, tmp); os.remove(voice_wav)
        if spec.get('music') == 'auto': os.remove(music)
        music = None
    if music:
        tmp2 = out + '.tmp2.mp4'
        r = subprocess.run(['ffmpeg','-y','-loglevel','error','-i',tmp,'-i',music,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k',
            '-af',f'afade=t=in:d=0.5,afade=t=out:st={total-1.5}:d=1.5,volume=0.6','-shortest',tmp2])
        if r.returncode != 0: sys.exit('audio mux failed')
        os.replace(tmp2, tmp)
    os.replace(tmp, out)
    print(f'ok {out} {total}s')
asyncio.run(main())
