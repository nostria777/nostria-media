import asyncio, os, sys
sys.path.insert(0,'.')
from PIL import Image, ImageFilter
from playwright.async_api import async_playwright
from h25.fonts import FONTS, SERIF, SANS, img
im=Image.open('h25/hotelkonak_top.jpg').convert('RGB')
for box in [(610,15,740,62),(36,372,192,394),(330,250,505,365),(525,415,735,442),(36,612,380,630),(148,577,240,593),(630,650,748,664)]:
    r=im.crop(box).filter(ImageFilter.GaussianBlur(9)); im.paste(r,box)
im.crop((0,0,780,700)).save('h25/konak_blur.png')
H=f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;position:relative;overflow:hidden}}
.top{{position:absolute;top:150px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center}}
.top b{{font:500 34px {SERIF};letter-spacing:.36em}} .top span{{font:500 22px {SANS};letter-spacing:.24em;color:#C9B68C}}
h1{{position:absolute;top:240px;left:80px;right:80px;font:500 86px/1.02 {SERIF}}} h1 em{{font-style:italic;color:#C9B68C}}
.shot{{position:absolute;left:80px;top:575px;width:920px;border-radius:28px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6)}}
.shot img{{width:100%;display:block}}
.ring{{position:absolute;border:6px solid #C9B68C;border-radius:22px;box-shadow:0 0 0 9999px rgba(11,11,12,.0)}}
.tag{{position:absolute;background:#C9B68C;color:#0B0B0C;font:600 34px {SANS};padding:16px 24px;border-radius:14px}}
.sub{{position:absolute;top:1432px;left:80px;right:80px;font:500 30px/1.4 {SANS};color:#ABA79E}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>IZA SCENE · 25. 12.</span></div>
<h1>Danas provjeravamo hotele.<br><em>Kao gost.</em></h1>
<div class='shot'><img src='{img("h25/konak_blur.png")}'>
<div class='ring' style='left:{516*920/780-10}px;top:{247*920/780-10}px;width:{226*920/780+20}px;height:{120*920/780+20}px'></div>
<div class='tag' style='left:{150}px;top:{392*920/780+300}px'>Broj je slika. Ne može se pozvati.</div></div>
<div class='sub'>Jedan od 8 hotelskih sajtova, na telefonu. Ime smo zamutili.</div>
</body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        open('h25/story.html','w').write(H); await pg.goto('file://'+os.path.abspath('h25/story.html')); await pg.wait_for_timeout(600)
        await pg.screenshot(path='h25/story_25.png'); await b.close()
asyncio.run(main())
