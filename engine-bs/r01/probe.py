import asyncio, os, json, sys
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
URLS=sys.argv[1:]
JS="""()=>{const a=[...document.querySelectorAll('a')];const t=document.body.innerText;
return {title:document.title,tel:a.filter(x=>x.href.startsWith('tel:')).length,wa:a.filter(x=>/wa.me|whatsapp/.test(x.href)).length,
pdf:a.filter(x=>/\\.pdf/i.test(x.href)).map(x=>x.href).slice(0,3),meni:a.filter(x=>/meni|menu|jelovnik/i.test(x.textContent+x.href)).map(x=>x.href).slice(0,4),
rez:a.filter(x=>/rezerv|reserv|book/i.test(x.textContent+x.href)).map(x=>x.textContent.trim().slice(0,30)+'|'+x.href).slice(0,4),
phoneText:(t.match(/(\\+387|033|061|062|063)[\\d\\s\\/-]{6,}/g)||[]).slice(0,3),h:document.documentElement.scrollHeight,
sw:document.documentElement.scrollWidth,len:t.length}}"""
async def one(b,u):
    k=u.split('//')[1].split('/')[0].replace('www.','').split('.')[0]
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA)
    pg=await ctx.new_page()
    try:
        r=await pg.goto(u,wait_until="load",timeout=45000); st=r.status if r else None
        await pg.wait_for_timeout(3500)
        await pg.screenshot(path=f"r01/{k}_top.jpg",type="jpeg",quality=90)
        info=await pg.evaluate(JS); info['status']=st; info['url']=pg.url
        print(k,json.dumps(info,ensure_ascii=False))
    except Exception as e: print(k,"ERR",str(e)[:120])
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        await asyncio.gather(*[one(b,u) for u in URLS]); await b.close()
asyncio.run(main())
