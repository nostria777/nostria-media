import asyncio, os, sys, json
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
JOBS={
 "bistrik_map":("https://hotelbistrik.com/","Ova stranica ne može"),
 "kovaci_tel":("https://www.hotelkovaci.com/","573 700"),
 "president_tel":("https://hotelpresident.ba/","+387"),
 "bristol_tel":("https://www.bristol.ba/","+387"),
}
async def one(b,k,u,txt):
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA)
    pg=await ctx.new_page()
    try: await pg.goto(u,wait_until="load",timeout=60000)
    except Exception as e: print(k,e)
    await pg.wait_for_timeout(4000)
    # scroll slowly whole page to trigger lazy content
    h=await pg.evaluate("document.documentElement.scrollHeight")
    for y in range(0,h,500): await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(120)
    await pg.wait_for_timeout(1500)
    r=await pg.evaluate("""(t)=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;const out=[];
      while(n=w.nextNode()){if(n.textContent.includes(t)){const e=n.parentElement;const r=e.getBoundingClientRect();
      if(r.width>0){out.push({tag:e.tagName,txt:e.textContent.trim().slice(0,80),inA:!!e.closest('a'),href:e.closest('a')?e.closest('a').href:null,y:r.top+scrollY,x:r.left,w:r.width,h:r.height})}}}return out}""",txt)
    print(k,json.dumps(r,ensure_ascii=False)[:900])
    if r:
        y=r[-1]["y"] if k!="bistrik_map" else r[0]["y"]
        await pg.evaluate(f"scrollTo(0,{max(0,y-420)})"); await pg.wait_for_timeout(1200)
        sy=await pg.evaluate("scrollY"); print(k,"scrollY",sy,"elem_y_in_view",y-sy)
        await pg.screenshot(path=f"{k}.jpg",type="jpeg",quality=92)
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        await asyncio.gather(*[one(b,k,*v) for k,v in JOBS.items()])
        await b.close()
asyncio.run(main())
