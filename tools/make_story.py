"""Render Instagram story frames (1080x1920 JPEG) or highlight covers from a JSON spec.
Usage: python3 make_story.py spec.json outdir
Spec: {"frames":[{"kicker":"GST","title":"..","big":"01","text":"with **bold**","list":[..],"box":"..","small":"..","tap":"Tap →"}]}
   or {"covers":["gst","itr","deadlines","tips","business"]}
Text stays inside the story safe zone (300 px from the top, 360 px from the bottom)."""
import sys, json, asyncio, pathlib
from playwright.async_api import async_playwright
HERE = pathlib.Path(__file__).resolve().parent
spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://' + str(HERE / 'story_template.html'))
        n = await pg.evaluate(f'build({json.dumps(spec)})'); await pg.wait_for_timeout(300)
        names = spec.get('covers') or [f'story{i+1}' for i in range(n)]
        for i in range(n):
            await pg.locator(f'#f{i}').screenshot(path=str(out / f'{names[i] if spec.get("covers") else "story"+str(i+1)}.jpg'), type='jpeg', quality=92)
        await b.close()
    print('ok', n)
asyncio.run(main())
