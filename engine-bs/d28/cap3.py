import asyncio, os
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA,locale="bs-BA")
        pg=await ctx.new_page(); await pg.goto("https://travelcentar.ba/",wait_until="load",timeout=60000); await pg.wait_for_timeout(2500)
        for y in range(0,3000,500): await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(200)
        r=await pg.evaluate("""[...document.querySelectorAll('*')].filter(e=>e.children.length==0&&/^\\d+ KM$/.test(e.textContent.trim())).slice(0,4).map(e=>{const r=e.getBoundingClientRect();return [e.textContent.trim(),Math.round(r.top+scrollY),Math.round(r.left),Math.round(r.width)]})""")
        print(r)
        y=r[1][1]-150 if len(r)>1 else 2090
        await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(1500)
        print("scroll",y, await pg.evaluate("scrollY"))
        await pg.screenshot(path="off2.jpg",type="jpeg",quality=92); await b.close()
asyncio.run(main())
