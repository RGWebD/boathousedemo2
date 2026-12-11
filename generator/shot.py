import sys,asyncio
from playwright.async_api import async_playwright
base=sys.argv[1]; tag=sys.argv[2]; paths=sys.argv[3:] or ['']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for w,h in [(1440,900),(390,844)]:
            ctx=await b.new_context(viewport={'width':w,'height':h})
            await ctx.add_init_script("try{sessionStorage.setItem('bh-ign','1')}catch(e){}")
            pg=await ctx.new_page(); errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            for path in paths:
                await pg.goto(base+path,wait_until='networkidle'); await pg.wait_for_timeout(2200)
                n=(path.strip('/').replace('/','_') or 'home')
                await pg.screenshot(path=f'shots/{tag}-{n}-{w}.png')
                await pg.add_style_tag(content='html{scroll-behavior:auto!important}'); await pg.evaluate('async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){scrollTo(0,y);await new Promise(r=>setTimeout(r,70))}scrollTo(0,0)}'); await pg.wait_for_timeout(900)
                await pg.screenshot(path=f'shots/{tag}-{n}-{w}-full.png',full_page=True)
                sw=await pg.evaluate('document.documentElement.scrollWidth'); print(path,w,'scrollW',sw,errs[-3:]); errs.clear()
            await ctx.close()
        await b.close()
asyncio.run(main())
