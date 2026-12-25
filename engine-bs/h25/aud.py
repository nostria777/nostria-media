import asyncio, os, sys, time, json
from playwright.async_api import async_playwright
PROXY=os.environ.get("HTTPS_PROXY")
SITES=sys.argv[1:]
async def one(b,u):
    k=u.split('//')[1].split('/')[0].replace('www.','').split('.')[0]
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,locale="bs-BA",user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    pg=await ctx.new_page(); t=time.time()
    try: await pg.goto(u,wait_until="load",timeout=60000)
    except Exception as e: print(k,"goto",e)
    lt=time.time()-t
    await pg.wait_for_timeout(3500)
    await pg.screenshot(path=f"h25/{k}_top.jpg",type="jpeg",quality=90)
    info=await pg.evaluate("""()=>{const a=[...document.querySelectorAll('a')];return {title:document.title,
     tel:a.filter(x=>(x.href||'').startsWith('tel:')).map(x=>x.href).slice(0,5),
     wa:a.filter(x=>/wa\\.me|whatsapp/.test(x.href||'')).map(x=>x.href).slice(0,3),
     book:a.filter(x=>/book|rezerv|reserv/i.test((x.textContent||'')+(x.href||''))).map(x=>(x.textContent.trim().slice(0,30)+' -> '+x.href)).slice(0,6),
     h:document.documentElement.scrollHeight, lang:document.documentElement.lang,
     price:/(KM|BAM|€|EUR)\\s?\\d|\\d\\s?(KM|BAM|€|EUR)/.test(document.body.innerText),
     txt:document.body.innerText.slice(0,600)}}""")
    info["load"]=round(lt,1); print(k,json.dumps(info,ensure_ascii=False)[:1500])
    try: await pg.screenshot(path=f"h25/{k}_full.jpg",type="jpeg",quality=70,full_page=True)
    except Exception as e: print(k,"full",e)
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":PROXY})
        await asyncio.gather(*[one(b,u) for u in SITES])
        await b.close()
asyncio.run(main())
