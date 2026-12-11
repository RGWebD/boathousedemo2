import asyncio
from playwright.async_api import async_playwright
B='https://rgwebd.github.io/boathousedemo2/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for w,h in [(1440,900),(390,844)]:
      ctx=await b.new_context(viewport={'width':w,'height':h}); await ctx.add_init_script("try{sessionStorage.setItem('bh-ign','1')}catch(e){}")
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      for path,name in [('gallery/','gallery'),('services/outboard-repair/','service'),('','home'),('melbourne-fl/palm-bay/','area')]:
        await pg.goto(B+path,wait_until='networkidle'); await pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        await pg.evaluate('async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){scrollTo(0,y);await new Promise(r=>setTimeout(r,50))}scrollTo(0,0)}'); await pg.wait_for_timeout(1500)
        vis=await pg.evaluate("""()=>{const sel='figcaption,.caption,[class*=caption],.osd,.osd-l,.pc-flag,.a-no';return [...document.querySelectorAll(sel)].filter(e=>{const s=getComputedStyle(e);return s.display!=='none'&&s.visibility!=='hidden'&&e.getBoundingClientRect().width>0}).length}""")
        figs=await pg.evaluate("document.querySelectorAll('figcaption').length")
        gal=await pg.evaluate("(()=>{const g=document.querySelector('[data-gal]');return g?[g.dataset.live||'fallback',g.children.length,[...g.querySelectorAll('*')].filter(e=>e.tagName!=='IMG'&&e.textContent.trim()).length]:null})()")
        print(w,name,'visible caption/overlay els:',vis,'figcaptions:',figs,'gallery:',gal,'scrollW',await pg.evaluate('document.documentElement.scrollWidth'),errs)
        if name in ('gallery','service'):
          await pg.screenshot(path=f'shots/cap-{name}-{w}.png')
          await pg.screenshot(path=f'shots/cap-{name}-{w}-full.png',full_page=True)
        if name=='gallery':
          await pg.click('.gal .gi'); await pg.wait_for_timeout(700); await pg.screenshot(path=f'shots/cap-lightbox-{w}.png'); await pg.keyboard.press('Escape')
        if name=='home':
          await pg.screenshot(path=f'shots/cap-home-{w}.png')
          if w==1440:
            await pg.click('[data-pnav="1"]'); await pg.wait_for_timeout(1200); await pg.screenshot(path=f'shots/cap-home-{w}-slide2.png')
      await ctx.close()
    await b.close()
asyncio.run(main())
