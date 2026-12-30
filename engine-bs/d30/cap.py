import asyncio, os, json, sys
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA,locale="bs-BA")
        pg=await ctx.new_page()
        for name,url in [("tc","https://travelcentar.ba/")]:
            try:
                r=await pg.goto(url,wait_until="load",timeout=45000); print(name,r.status if r else None)
                await pg.wait_for_timeout(4000)
                await pg.screenshot(path=f"d30/{name}_top.jpg",type="jpeg",quality=92)
                if name=="tc":
                    h=await pg.evaluate("document.documentElement.scrollHeight"); print("H",h)
                    for y in range(0,h,600): await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(120)
                    await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(800)
                    await pg.screenshot(path="d30/tc_full.jpg",type="jpeg",quality=88,full_page=True)
                    links=await pg.evaluate("""[...document.querySelectorAll('a')].map(a=>({t:a.innerText.trim().slice(0,60),h:a.href})).filter(a=>a.t)""")
                    json.dump(links,open("d30/links.json","w"),ensure_ascii=False,indent=0)
            except Exception as e: print(name,"ERR",e)
        await b.close()
asyncio.run(main())
