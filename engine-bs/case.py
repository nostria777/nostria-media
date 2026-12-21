import asyncio,os
from playwright.async_api import async_playwright
from carousels import slide, li, SERIF, SANS
from reels import img
num=lambda big,lab,sub: f"<div style='padding:30px 0;border-bottom:2px solid #C9BFA9'><div style='font:500 120px/1 {SERIF};color:#0B0B0C'>{big}</div><div style='font:500 36px/1.3 {SANS};margin-top:14px'>{lab}</div><div style='font:500 26px {SANS};color:#6B675F;margin-top:6px'>{sub}</div></div>"
S=[
 ("dark","<div class='k'>REZULTAT · TRAVEL CENTAR SARAJEVO</div><h1>4,5× više <em>ljudi</em> za mjesec dana.</h1><p style='margin-top:60px'>Novi sajt i objave s cijenom na svakoj ponudi. Instagram, 16. 11. – 20. 12. 2026.</p>"),
 ("light","<div class='k'>PRAVE BROJKE · @TRAVELCENTARSA</div>"+num("+349%","različitih ljudi vidjelo profil","803 osobe")+num("+259%","pregleda od ljudi koji ih ne prate","1.825 pregleda")+num("+97%","pregleda od pratilaca","3.667 pregleda")+"<p style='font-size:24px;margin-top:26px;color:#6B675F'>U odnosu na prethodni period iste dužine.</p>"),
 ("dark",f"<div class='k'>PRAVI EKRAN, BEZ ULJEPŠAVANJA</div><div class='shot' style='width:820px;margin:10px auto 0'><img src='{img('tc/dash.jpg')}'></div><p style='margin-top:40px;font-size:28px'>Instagram statistika @travelcentarsa, direktno iz aplikacije.</p>"),
 ("light","<div class='k'>ŠTA SMO PROMIJENILI</div><div style='margin-top:10px'>"+li(["Novi sajt travelcentar.ba, prilagođen telefonu","Cijena „već od“ na svakoj ponudi","Poziv, WhatsApp i Viber jednim dodirom","Reelsi koji dolaze do novih ljudi","Svaka objava u istom stilu, s cijenom"])+"</div>"),
 ("dark","<div class='k'>VAŠA FIRMA?</div><h1>Gdje <em>vaša</em> firma gubi kupce?</h1><p style='margin-top:60px'>Besplatna analiza za 48 h · link u biu</p>"),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for i,(th,inner) in enumerate(S,1):
            open('tmp_s.html','w').write(slide(th,inner,i,len(S)))
            await pg.goto('file://'+os.path.abspath('tmp_s.html')); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'posts/4-rezultat-tc-{i}.png')
        await b.close()
asyncio.run(main())
