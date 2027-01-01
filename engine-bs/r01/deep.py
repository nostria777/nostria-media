import asyncio, os, json
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
FIND="""(re)=>{const R=new RegExp(re);const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;const out=[];
while(n=w.nextNode()){if(R.test(n.textContent)){const e=n.parentElement;const r=e.getBoundingClientRect();
if(r.width>0&&r.height>0){out.push({txt:e.textContent.trim().slice(0,60),inA:!!e.closest('a'),href:e.closest('a')?e.closest('a').href:null,y:Math.round(r.top+scrollY),h:Math.round(r.height)})}}}return out}"""
JOBS=[("kibe","https://kibemahala.ba/bs/","\\+387 61"),("princ","https://parkprinceva.ba/","\\+387 6"),("dveri","https://dveri.co.ba/?lang=bs","\\+387 33"),
("avlija","https://www.restoranavlija.com/","\\+387"),("galija","https://galija.ba/","coming|soon"),
("kibe_meni","https://kibemahala.ba/bs/meni.php","KM|BAM"),("dveri_meni","https://dveri.co.ba/?page_id=72","KM|BAM"),("avlija_meni","https://www.restoranavlija.com/menu","KM|BAM")]
async def one(b,k,u,re):
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA)
    pg=await ctx.new_page()
    try:
        await pg.goto(u,wait_until="load",timeout=60000); await pg.wait_for_timeout(3000)
        h=await pg.evaluate("document.documentElement.scrollHeight")
        for y in range(0,h,500): await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(100)
        await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f"r01/{k}_full.jpg",type="jpeg",quality=80,full_page=True)
        r=await pg.evaluate(FIND,re)
        print(k,pg.url,json.dumps(r,ensure_ascii=False)[:700])
        imgs=await pg.evaluate("[...document.images].filter(i=>i.getBoundingClientRect().width>250).map(i=>i.src).slice(0,6)")
        print(k,"bigimgs",imgs[:6])
        for j,it in enumerate(r[:3]):
            await pg.evaluate(f"scrollTo(0,{max(0,it['y']-380)})"); await pg.wait_for_timeout(900)
            await pg.screenshot(path=f"r01/{k}_v{j}.jpg",type="jpeg",quality=92)
    except Exception as e: print(k,"ERR",str(e)[:150])
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        await asyncio.gather(*[one(b,*j) for j in JOBS]); await b.close()
asyncio.run(main())
