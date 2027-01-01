import asyncio, os
from playwright.async_api import async_playwright
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":os.environ["HTTPS_PROXY"]})
        ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA)
        pg=await ctx.new_page(); await pg.goto("https://parkprinceva.ba/",wait_until="load",timeout=60000); await pg.wait_for_timeout(3000)
        print(await pg.evaluate("""()=>{const e=[...document.querySelectorAll('h1,h2,h3,div,span,p')].find(x=>/JEDINSTVENO/i.test(x.textContent)&&x.children.length==0);if(!e)return null;const s=getComputedStyle(e);return {t:e.textContent,tag:e.tagName,ov:s.textOverflow,ws:s.whiteSpace,sw:e.scrollWidth,cw:e.clientWidth}}"""))
        await b.close()
asyncio.run(main())
