import asyncio, os
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
async def one(b,k,u):
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA)
    pg=await ctx.new_page(); await pg.goto(u,wait_until="load",timeout=60000)
    for t in [2,5,9]:
        await pg.wait_for_timeout(t*1000 if t==2 else 3500)
        await pg.screenshot(path=f"h25/v_{k}_{t}.jpg",type="jpeg",quality=88)
    if k=="bristol":
        print(await pg.evaluate("[...document.querySelectorAll('a')].filter(a=>/plus\\.google|google\\.com\\/\\+/.test(a.href)||a.querySelector('img[src*=plus],img[src*=google]')).map(a=>a.href)"))
        print(await pg.evaluate("[...document.querySelectorAll('img')].filter(i=>/plus|gplus|google/i.test(i.src)).map(i=>i.src+' '+(i.closest('a')?i.closest('a').href:'-'))"))
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        await asyncio.gather(one(b,"bristol","https://www.bristol.ba/"),one(b,"saraj","https://hotelsaraj.com/"),one(b,"kovaci","https://www.hotelkovaci.com/"))
        await b.close()
asyncio.run(main())
