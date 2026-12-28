import asyncio, os, json, time
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
async def ctxp(b):
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA,locale="bs-BA")
    return ctx, await ctx.new_page()
async def google(b):
    ctx,pg=await ctxp(b)
    await pg.goto("https://www.google.com/search?q=travel+centar+sarajevo&hl=bs&gl=ba",timeout=60000); await pg.wait_for_timeout(3000)
    await pg.screenshot(path="g1.jpg",type="jpeg",quality=92); print("google",pg.url[:80])
    await ctx.close()
async def offers(b):
    ctx,pg=await ctxp(b)
    await pg.goto("https://travelcentar.ba/",wait_until="load",timeout=60000); await pg.wait_for_timeout(2500)
    for y in (1400,2000): 
        await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f"off_{y}.jpg",type="jpeg",quality=92)
    await pg.evaluate("scrollTo(0,27900)"); await pg.wait_for_timeout(1500); await pg.screenshot(path="kontakt.jpg",type="jpeg",quality=92)
    await pg.goto("https://travelcentar.ba/ponuda/avio-karte-sarajevo-istanbul-turkish-airlines/",wait_until="load",timeout=60000); await pg.wait_for_timeout(2500)
    await pg.screenshot(path="detail.jpg",type="jpeg",quality=92)
    await pg.screenshot(path="detail_full.jpg",type="jpeg",quality=85,full_page=True)
    await ctx.close()
async def wa(b):
    ctx,pg=await ctxp(b)
    await pg.goto("https://wa.me/38761138555",timeout=60000); await pg.wait_for_timeout(3500)
    await pg.screenshot(path="wa.jpg",type="jpeg",quality=92); print("wa",pg.url[:80])
    await ctx.close()
async def film(b):
    ctx,pg=await ctxp(b)
    cdp=await ctx.new_cdp_session(pg); await cdp.send("Network.setCacheDisabled",{"cacheDisabled":True})
    t0=time.time(); shots=[]
    nav=asyncio.create_task(pg.goto("https://travelcentar.ba/",wait_until="load",timeout=60000))
    for i in range(12):
        await asyncio.sleep(0.25)
        try: await pg.screenshot(path=f"f_{i:02d}.jpg",type="jpeg",quality=80); shots.append((i,round(time.time()-t0,2)))
        except Exception as e: print(e)
    await nav
    m=await pg.evaluate("""()=>{const n=performance.getEntriesByType('navigation')[0];const p=performance.getEntriesByType('paint').map(x=>[x.name,Math.round(x.startTime)]);return {dcl:Math.round(n.domContentLoadedEventEnd),load:Math.round(n.loadEventEnd),p}}""")
    print("film",shots,m)
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        await asyncio.gather(*[asyncio.wait_for(f(b),90) for f in (google,offers)],return_exceptions=True)
        for k in range(3): await film(b)
        await b.close()
asyncio.run(main())
