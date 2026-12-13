"""Render a NEXERA reel from a JSON spec.
Usage: python3 make_reel.py spec.json out.mp4 [--preview preview.jpg]
Spec: {"scenes":[{"seconds":4,"kicker":"..","title":"..","pills":[..],"tag":"..","card":"text with **bold**","cta":"..","small":"..","number":"1"}]}
The first scene is the hook: it is fully visible at frame 0 (no fade-in) so the cover and first second read instantly.
Optional "music": path to an audio file (royalty-free only); it is trimmed and faded to the video length.
"""
import sys, json, asyncio, subprocess, os, pathlib
from playwright.async_api import async_playwright
HERE = pathlib.Path(__file__).resolve().parent
spec_path, out = sys.argv[1], sys.argv[2]
preview = sys.argv[sys.argv.index('--preview')+1] if '--preview' in sys.argv else None
spec = json.load(open(spec_path))
FPS = 30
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
    if music:
        tmp2 = out + '.tmp2.mp4'
        r = subprocess.run(['ffmpeg','-y','-loglevel','error','-i',tmp,'-i',music,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k',
            '-af',f'afade=t=in:d=0.5,afade=t=out:st={total-1.5}:d=1.5,volume=0.6','-shortest',tmp2])
        if r.returncode != 0: sys.exit('audio mux failed')
        os.replace(tmp2, tmp)
    os.replace(tmp, out)
    print(f'ok {out} {total}s')
asyncio.run(main())
