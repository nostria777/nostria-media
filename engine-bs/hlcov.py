import asyncio,os
from playwright.async_api import async_playwright
from reels import FONTS
SERIF="'CaronFix','Corm',Georgia,serif"; SANS="'Int',Arial,sans-serif"
def page(letter,title):
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0}}
body{{width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#17161a 0,#0B0B0C 60%);position:relative}}
.ring{{position:absolute;left:240px;top:660px;width:600px;height:600px;border:3px solid #C9B68C;border-radius:50%;display:flex;align-items:center;justify-content:center}}
.ring i{{font:italic 500 360px/1 {SERIF};color:#C9B68C;margin-top:-28px}}
.t{{position:absolute;top:1560px;left:0;right:0;text-align:center;font:500 30px {SANS};letter-spacing:.42em;color:#ABA79E}}
.n{{position:absolute;top:330px;left:0;right:0;text-align:center;font:500 34px {SERIF};letter-spacing:.4em;color:#EDEAE4}}
</style></head><body><div class='n'>NOSTRIA</div><div class='ring'><i>{letter}</i></div><div class='t'>{title}</div></body></html>"""
P={'rezultati':('R','REZULTATI'),'usluge':('U','USLUGE'),'proces':('P','PROCES'),'kontakt':('K','KONTAKT')}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        for k,(l,t) in P.items():
            open('hl/c.html','w').write(page(l,t)); await pg.goto('file://'+os.path.abspath('hl/c.html')); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'hl/cover-{k}.png')
        await b.close()
asyncio.run(main())
