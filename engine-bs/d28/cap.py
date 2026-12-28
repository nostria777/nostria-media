import asyncio, os, json
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA,locale="bs-BA")
        pg=await ctx.new_page()
        await pg.goto("https://travelcentar.ba/",wait_until="load",timeout=60000)
        t=await pg.evaluate("JSON.stringify(performance.getEntriesByType('navigation')[0].toJSON())")
        print("NAV",t[:600])
        await pg.wait_for_timeout(3000)
        await pg.screenshot(path="tc_top.jpg",type="jpeg",quality=92)
        h=await pg.evaluate("document.documentElement.scrollHeight"); print("H",h)
        for y in range(0,h,600): await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(150)
        await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(1000)
        await pg.screenshot(path="tc_full.jpg",type="jpeg",quality=88,full_page=True)
        links=await pg.evaluate("""[...document.querySelectorAll('a')].map(a=>{const r=a.getBoundingClientRect();return {t:a.innerText.trim().slice(0,50),h:a.href,y:Math.round(r.top+scrollY),x:Math.round(r.left),w:Math.round(r.width),hh:Math.round(r.height)}}).filter(a=>a.w>0)""")
        json.dump(links,open("links.json","w"),ensure_ascii=False,indent=0)
        for l in links: print(l)
        await b.close()
asyncio.run(main())
