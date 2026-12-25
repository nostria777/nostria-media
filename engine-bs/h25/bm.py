import asyncio, os
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA)
        pg=await ctx.new_page(); await pg.goto("https://hotelbistrik.com/",wait_until="load",timeout=60000); await pg.wait_for_timeout(3000)
        h=await pg.evaluate("document.documentElement.scrollHeight")
        for y in range(0,h,400): await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(150)
        await pg.wait_for_timeout(3000)
        r=await pg.evaluate("""()=>{const e=[...document.querySelectorAll('.gm-err-container,.gm-err-message,[class*=gm-err]')][0]||[...document.querySelectorAll('div')].find(d=>d.children.length<3&&/ne može ispravno/.test(d.textContent));if(!e)return null;const r=e.getBoundingClientRect();return [r.top+scrollY,r.height,e.className]}""")
        print(r)
        if r:
            await pg.evaluate(f"scrollTo(0,{r[0]+r[1]/2-422})"); await pg.wait_for_timeout(1500)
            await pg.screenshot(path="bistrik_map.jpg",type="jpeg",quality=92)
        await b.close()
asyncio.run(main())
