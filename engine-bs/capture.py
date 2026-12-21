import asyncio, os
from playwright.async_api import async_playwright

PROXY = os.environ.get("HTTPS_PROXY")
HL = """(sel)=>{const el=sel();if(!el)return 'none';el.scrollIntoView({block:'center'});
const r=el.getBoundingClientRect();const d=document.createElement('div');
d.style.cssText=`position:fixed;left:${r.left-6}px;top:${r.top-6}px;width:${r.width+12}px;height:${r.height+12}px;border:3px solid #C9B68C;border-radius:10px;z-index:2147483647;box-shadow:0 0 0 9999px rgba(0,0,0,.35);pointer-events:none`;
document.body.appendChild(d);return JSON.stringify({x:r.left+r.width/2,y:r.top+r.height/2})}"""

JOBS = {
 "gigis": ("https://hairbygigis.com/", "()=>[...document.querySelectorAll('a')].find(a=>/zakazivanje|cenovnik/.test(a.getAttribute('href')||'')&&a.offsetParent)", "https://hairbygigis.com/zakazivanje"),
 "eurodental": ("https://eurodentalcentar.ba/", "()=>{const a=[...document.querySelectorAll('a[href*=contacts]')][1];return a&&a.parentElement}", "https://eurodentalcentar.ba/contacts"),
 "bodyart": ("https://www.bodyart.ba/", "()=>[...document.querySelectorAll('a')].find(a=>/personalni/.test(a.getAttribute('href')||'')&&a.offsetParent)", "https://www.bodyart.ba/personalni-treneri.html"),
 "faubc": ("https://faubc.ba/", "()=>{const h=[...document.querySelectorAll('*')].find(e=>e.children.length<4&&/Your Best Manicure Tips/.test(e.textContent)&&e.offsetParent);let p=h;for(let i=0;i<4&&p.parentElement;i++)p=p.parentElement;return h}", None),
 "rentacarin": ("https://rentacarin.ba/", "()=>[...document.querySelectorAll('body *')].find(e=>e.children.length<3&&/VIBER\\/WHATSAPP/.test(e.textContent)&&e.offsetParent)", None),
}

async def main():
    os.makedirs("shots", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"], proxy={"server": PROXY} if PROXY else None)
        ctx = await b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True,
              user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        for name,(url,sel,target) in JOBS.items():
            pg = await ctx.new_page()
            try:
                await pg.goto(url, wait_until="networkidle", timeout=45000)
            except Exception as e:
                print(name, "goto warn", e)
            await pg.wait_for_timeout(2500)
            # dismiss cookie banners if any
            for t in ["Prihvati","Accept","Slažem","OK","Prihvatam"]:
                try:
                    btn = pg.get_by_role("button", name=t)
                    if await btn.count(): await btn.first.click(timeout=1500)
                except Exception: pass
            await pg.screenshot(path=f"shots/{name}_0.png")
            res = await pg.evaluate(f"({HL})({sel})")
            await pg.wait_for_timeout(800)
            await pg.screenshot(path=f"shots/{name}_1.png")
            print(name, res)
            if target:
                r = await pg.goto(target, timeout=45000)
                await pg.wait_for_timeout(1200)
                print(name, "target status", r.status if r else None)
                await pg.screenshot(path=f"shots/{name}_2.png")
            await pg.close()
        await b.close()
asyncio.run(main())
