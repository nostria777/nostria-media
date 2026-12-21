import asyncio, os, shutil, sys
from playwright.async_api import async_playwright
PROXY = os.environ.get("HTTPS_PROXY")
RIPPLE = open("motion.py").read().split('RIPPLE = """')[1].split('"""')[0]

JOBS = {
 "bodyart": dict(url="https://www.bodyart.ba/", target="https://www.bodyart.ba/personalni-treneri.html",
   sel="()=>[...document.querySelectorAll('a')].find(a=>/personalni/.test(a.getAttribute('href')||'')&&a.offsetParent)"),
 "gigis": dict(url="https://hairbygigis.com/", target="https://hairbygigis.com/zakazivanje", menu=(363,62),
   sel="()=>[...document.querySelectorAll('a[href=\"/zakazivanje\"]')].find(a=>{const r=a.getBoundingClientRect();return r.left>=0&&r.width>0})", noscroll=True),
 "faubc": dict(url="https://faubc.ba/", target=None,
   sel="()=>[...document.querySelectorAll('*')].find(e=>e.children.length<4&&/How to strengthen brittle/.test(e.textContent)&&e.offsetParent)", noripple=True),
 "rentacarin": dict(url="https://rentacarin.ba/", target=None,
   sel="()=>[...document.querySelectorAll('body *')].find(e=>e.children.length<3&&/VIBER\\/WHATSAPP/.test(e.textContent)&&e.offsetParent)", noscroll=True),
}

async def run(k):
    j = JOBS[k]; out = f"cap_{k}"
    if os.path.exists(out): shutil.rmtree(out)
    os.makedirs(f"{out}/B")
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"], proxy={"server": PROXY})
        ctx = await b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg = await ctx.new_page()
        try: await pg.goto(j["url"], wait_until="domcontentloaded", timeout=60000)
        except Exception as e: print("goto", e)
        await pg.wait_for_timeout(4500)
        for t in ["Prihvati","Accept","Slažem se","Prihvatam","OK","Prihvati sve"]:
            try:
                bt = pg.get_by_role("button", name=t)
                if await bt.count(): await bt.first.click(timeout=1200)
            except Exception: pass
        await pg.screenshot(path=f"{out}/top.jpg", type="jpeg", quality=92)
        n = 0
        async def snap(c):
            nonlocal n
            for _ in range(c):
                await pg.screenshot(path=f"{out}/B/{n:04d}.jpg", type="jpeg", quality=90); n += 1
        if j.get("menu"):
            await snap(8); await pg.mouse.click(*j["menu"]); await pg.wait_for_timeout(900); await snap(8)
        if not j.get("noscroll"):
            ty = await pg.evaluate(f"(()=>{{const e=({j['sel']})();const r=e.getBoundingClientRect();return Math.max(0,r.top+scrollY-422+r.height/2)}})()")
            await snap(6)
            N = 36
            for i in range(1, N+1):
                f = i/N; e = f*f*(3-2*f)
                await pg.evaluate(f"window.scrollTo(0,{ty*e})"); await snap(1)
        else:
            await snap(10)
        pos = await pg.evaluate(f"(()=>{{const e=({j['sel']})();const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,r.top,r.height]}})()")
        print(k, "pos", pos)
        await snap(8)
        if not j.get("noripple"):
            for i in range(10):
                await pg.evaluate(f"({RIPPLE})([{pos[0]},{pos[1]},{i/9}])"); await snap(1)
        await snap(4)
        await pg.screenshot(path=f"{out}/hit.jpg", type="jpeg", quality=92)
        if j.get("target"):
            r = await pg.goto(j["target"], timeout=60000); await pg.wait_for_timeout(2000)
            print(k, "target", r.status if r else None)
            await pg.screenshot(path=f"{out}/result.jpg", type="jpeg", quality=92)
        await b.close()

for k in (sys.argv[1:] or JOBS):
    asyncio.run(run(k))
