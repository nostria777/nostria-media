import asyncio, os, sys
sys.path.insert(0,'.')
from PIL import Image
from playwright.async_api import async_playwright
from h25.fonts import FONTS, SERIF, SANS, img
im=Image.open('d28/tc_top.jpg').convert('RGB').crop((0,380,780,1620)); im.save('d28/s_crop.png')
W=600; sc=W/780; H=int(1240*sc); T=440; L=80
def r(x,y,w,h): return f"left:{x*sc-10}px;top:{(y-380)*sc-10}px;width:{w*sc+20}px;height:{h*sc+20}px"
HT=f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;position:relative;overflow:hidden}}
.top{{position:absolute;top:150px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center}}
.top b{{font:500 34px {SERIF};letter-spacing:.36em}} .top span{{font:500 22px {SANS};letter-spacing:.24em;color:#C9B68C}}
h1{{position:absolute;top:235px;left:80px;right:80px;font:500 80px/1.04 {SERIF}}} h1 em{{font-style:italic;color:#C9B68C}}
.shot{{position:absolute;left:{L}px;top:{T}px;width:{W}px;height:{H}px;border-radius:30px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6);border:2px solid #26252a}}
.shot img{{width:100%;display:block}}
.ring{{position:absolute;border:6px solid #C9B68C;border-radius:20px}}
.note{{position:absolute;left:{L+W+36}px;width:230px;font:500 29px/1.3 {SANS};color:#EDEAE4}}
.note i{{display:block;font:500 20px {SANS};letter-spacing:.22em;color:#C9B68C;font-style:normal;margin-bottom:10px}}
.note:before{{content:'';position:absolute;left:-36px;top:14px;width:26px;height:3px;background:#C9B68C}}
.sub{{position:absolute;top:{T+H+34}px;left:80px;right:80px;font:500 26px {SANS};letter-spacing:.06em;color:#8C887F}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>IZA SCENE · 28. 12.</span></div>
<h1>Ponedjeljak: sajt klijenta,<br><em>na telefonu.</em></h1>
<div class='shot'><img src='{img("d28/s_crop.png")}'>
<div class='ring' style='{r(40,1090,504,88)}'></div>
<div class='ring' style='{r(515,1450,190,90)}'></div></div>
<div class='note' style='top:{T+(1095-380)*sc}px'><i>01</i>WhatsApp na jedan dodir.</div>
<div class='note' style='top:{T+(1440-380)*sc}px'><i>02</i>Cijena na prvom ekranu.</div>
<div class='sub'>Travel Centar Sarajevo · travelcentar.ba</div>
</body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        open('d28/story.html','w').write(HT); await pg.goto('file://'+os.path.abspath('d28/story.html')); await pg.wait_for_timeout(800)
        await pg.screenshot(path='d28/story_28.png'); await b.close()
asyncio.run(main())
