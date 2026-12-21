import asyncio, os, math
from playwright.async_api import async_playwright
P=os.environ.get("HTTPS_PROXY")
def ease(x): x=max(0,min(1,x)); return 0.5-0.5*math.cos(math.pi*x)
def y_at(t):
  if t<1.6: return 120*ease(t/1.6)
  if t<4.2: return 120+(1880-120)*ease((t-1.6)/2.6)
  return 1880
async def main():
  os.makedirs("sf",exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":P})
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True)
    pg=await ctx.new_page()
    await pg.goto("https://travelcentar.ba/",wait_until="networkidle",timeout=90000); await pg.wait_for_timeout(2500)
    # preload images down the page
    for y in range(0,2800,400): await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(250)
    await pg.evaluate("document.documentElement.style.scrollBehavior='auto'")
    N=int(7.6*30)
    for i in range(N):
      t=i/30; await pg.evaluate(f"window.scrollTo(0,{y_at(t):.1f})")
      await pg.screenshot(path=f"sf/{i:04d}.jpg",type="jpeg",quality=88)
    await b.close()
asyncio.run(main())
