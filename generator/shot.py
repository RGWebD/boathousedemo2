import sys,asyncio
from playwright.async_api import async_playwright
base=sys.argv[1]; tag=sys.argv[2]; paths=sys.argv[3:] or ['']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,h in [(1440,900),(390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
            errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            for path in paths:
                await pg.goto(base+path,wait_until='networkidle'); await pg.wait_for_timeout(2600)
                n=(path.strip('/').replace('/','_') or 'home')
                await pg.screenshot(path=f'shots/{tag}-{n}-{w}.png')
                await pg.screenshot(path=f'shots/{tag}-{n}-{w}-full.png',full_page=True)
                sw=await pg.evaluate('document.documentElement.scrollWidth'); print(path,w,'scrollW',sw,errs)
        await b.close()
asyncio.run(main())
