import asyncio,os
from playwright.async_api import async_playwright
from reels import FONTS
SERIF="CaronFix,Corm,Georgia,serif"; SANS="Int,Arial,sans-serif"
html=f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0}}
body{{width:1200px;height:630px;background:#0B0B0C;color:#EDEAE4;position:relative;font-family:{SANS}}}
.t{{position:absolute;top:76px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center}}
.t b{{font:500 34px {SERIF};letter-spacing:.36em;font-weight:500}} .t span{{font:500 17px {SANS};letter-spacing:.24em;color:#6B675F}}
.k{{position:absolute;left:80px;top:200px;font:500 18px {SANS};letter-spacing:.3em;color:#ABA79E}}
h1{{position:absolute;left:78px;top:242px;font:500 82px/1.02 {SERIF}}} em{{font-style:italic;color:#C9B68C}}
.f{{position:absolute;left:80px;right:80px;bottom:68px;border-top:2px solid #46443F;padding-top:30px;display:flex;justify-content:space-between;font:500 17px {SANS};letter-spacing:.24em;color:#ABA79E}}
</style></head><body><div class='t'><b>NOSTRIA</b><span>SARAJEVO</span></div>
<div class='k'>MARKETING AGENCIJA</div><h1>Vaša firma gubi <em>novac.</em><br>Mi nalazimo gdje.</h1>
<div class='f'><span>BESPLATNA ANALIZA VAŠE FIRME</span><span>NOSTRIA.AGENCY</span></div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1200,"height":630})
        open('og.html','w').write(html); await pg.goto('file://'+os.path.abspath('og.html')); await pg.wait_for_timeout(500)
        await pg.screenshot(path='og.png'); await b.close()
asyncio.run(main())
