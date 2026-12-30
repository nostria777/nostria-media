import asyncio, os, sys
sys.path.insert(0,'.')
from PIL import Image
from playwright.async_api import async_playwright
from h25.fonts import FONTS, SERIF, SANS, img
from PIL import ImageDraw
g=Image.open('d30/graph_frame.png').convert('RGB').crop((112,782,893,1180))
bgc=g.getpixel((700,355)); ImageDraw.Draw(g).rectangle((845-112,1128-782,893-112,1180-782),fill=bgc); g.save('d30/graph.png')
gw,gh=g.size; W=920; H=int(gh*W/gw); T=610
HT=f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;position:relative;overflow:hidden}}
.top{{position:absolute;top:150px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center}}
.top b{{font:500 34px {SERIF};letter-spacing:.36em}} .top span{{font:500 22px {SANS};letter-spacing:.24em;color:#C9B68C}}
h1{{position:absolute;top:250px;left:80px;right:80px;font:500 96px/1.02 {SERIF}}} h1 em{{font-style:italic;color:#C9B68C}}
.k{{position:absolute;top:490px;left:80px;right:80px;font:500 30px/1.4 {SANS};color:#ABA79E}}
.shot{{position:absolute;left:80px;top:{T}px;width:{W}px;height:{H+40}px;border-radius:28px;overflow:hidden;background:#0d1016;border:2px solid #2a2930;box-shadow:0 30px 80px rgba(0,0,0,.6);padding:20px 0}}
.shot img{{width:100%;display:block}}
.num{{position:absolute;top:{T+H+110}px;left:80px;font:500 150px/1 {SERIF};color:#C9B68C}}
.lab{{position:absolute;top:{T+H+280}px;left:80px;right:80px;font:500 34px/1.35 {SANS}}}
.src{{position:absolute;top:{T+H+370}px;left:80px;right:80px;font:500 22px {SANS};letter-spacing:.08em;color:#8C887F}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>REZULTAT · 30. 12.</span></div>
<h1>Pravi graf.<br><em>Bez uljepšavanja.</em></h1>
<div class='k'>Travel Centar Sarajevo, 35 dana nakon novog sajta.</div>
<div class='shot'><img src='{img("d30/graph.png")}'></div>
<div class='num'>+348,6%</div>
<div class='lab'>više ljudi je vidjelo njihov profil.</div>
<div class='src'>INSTAGRAM @TRAVELCENTARSA · 16. 11. – 20. 12. 2026.</div>
</body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        open('d30/story.html','w').write(HT); await pg.goto('file://'+os.path.abspath('d30/story.html')); await pg.wait_for_timeout(900)
        await pg.screenshot(path='d30/story_30.png'); 
        print(await pg.evaluate("[...document.querySelectorAll('.src,.lab,.num')].map(e=>{const r=e.getBoundingClientRect();return [e.className,r.right,r.bottom]})"))
        await b.close()
asyncio.run(main())
