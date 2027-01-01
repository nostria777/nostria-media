import asyncio, os, sys
sys.path.insert(0,'.')
from PIL import Image, ImageFilter
from playwright.async_api import async_playwright
from r01.fonts import FONTS, SERIF, SANS, img
im=Image.open('r01/kibe_v0.jpg').convert('RGB')
for box in [(120,565,660,620),(200,635,580,690),(395,790,520,832)]:
    r=im.crop(box).filter(ImageFilter.GaussianBlur(10)); im.paste(r,box)
im=im.crop((0,380,780,1000)); im.save('r01/story_shot.png')
sc=920/780; ry=(785-380)*sc
H=f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;position:relative;overflow:hidden}}
.top{{position:absolute;top:150px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center}}
.top b{{font:500 34px {SERIF};letter-spacing:.36em}} .top span{{font:500 22px {SANS};letter-spacing:.24em;color:#C9B68C}}
h1{{position:absolute;top:240px;left:80px;right:80px;font:500 86px/1.02 {SERIF}}} h1 em{{font-style:italic;color:#C9B68C}}
.shot{{position:absolute;left:80px;top:520px;width:920px;border-radius:28px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6)}}
.shot img{{width:100%;display:block}}
.ring{{position:absolute;border:6px solid #C9B68C;border-radius:22px}}
.tag{{position:absolute;background:#C9B68C;color:#0B0B0C;font:600 34px {SANS};padding:16px 24px;border-radius:14px}}
.sub{{position:absolute;top:1330px;left:80px;right:80px;font:500 30px/1.4 {SANS};color:#ABA79E}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>IZA SCENE · 1. 1.</span></div>
<h1>Danas provjeravamo restorane.<br><em>Kao gost.</em></h1>
<div class='shot'><img src='{img("r01/story_shot.png")}'>
<div class='ring' style='left:{260*sc}px;top:{ry-14}px;width:{270*sc}px;height:{50*sc+28}px'></div>
<div class='tag' style='left:130px;top:{ry+110}px'>Broj piše. Poziv na dodir ne radi.</div></div>
<div class='sub'>Jedan od 5 sajtova restorana u Sarajevu, na telefonu. Adresu i broj smo zamutili.</div>
</body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        open('r01/story.html','w').write(H); await pg.goto('file://'+os.path.abspath('r01/story.html')); await pg.wait_for_timeout(700)
        await pg.screenshot(path='r01/story_01.png'); await b.close()
asyncio.run(main())
