import asyncio,os
from playwright.async_api import async_playwright
from reels import FONTS, SERIF
SANS="'Int',Arial,sans-serif"
def page(letter,title,rows,foot):
    li=''.join(f"<div class='r'><span class='n'>{i+1:02d}</span><span class='t'>{a}</span>{f'<span class=p>{b}</span>' if b else ''}</div>" for i,(a,b) in enumerate(rows))
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;font-family:{SANS};position:relative}}
.top{{position:absolute;top:250px;left:96px;right:96px;display:flex;justify-content:space-between;align-items:center}}
.top b{{font:500 34px {SERIF};letter-spacing:.36em}} .top span{{font:500 21px {SANS};letter-spacing:.22em;color:#6B675F}}
.ring{{position:absolute;left:340px;top:370px;width:380px;height:380px;border:2px solid #C9B68C;border-radius:50%;display:flex;align-items:center;justify-content:center}}
.ring i{{font:italic 500 230px/1 {SERIF};color:#C9B68C;margin-top:-18px}}
h1{{position:absolute;top:810px;left:0;right:0;text-align:center;font:500 88px/1 {SERIF}}}
.list{{position:absolute;top:960px;left:120px;right:120px}}
.r{{display:flex;align-items:baseline;gap:26px;padding:18px 0;border-top:2px solid #26252280}}
.r:first-child{{border-top:none}} .n{{font:500 20px {SANS};letter-spacing:.2em;color:#C9B68C;width:44px}}
.t{{flex:1;font:400 34px/1.25 {SANS}}} .p{{font:500 30px {SANS};color:#C9B68C;white-space:nowrap}}
.foot{{position:absolute;bottom:360px;left:96px;right:96px;border-top:2px solid #46443F;padding-top:30px;display:flex;justify-content:space-between;font:500 21px {SANS};letter-spacing:.22em;color:#ABA79E}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>SARAJEVO</span></div>
<div class='ring'><i>{letter}</i></div><h1>{title}</h1><div class='list'>{li}</div>
<div class='foot'><span>{foot}</span><span>NOSTRIA.AGENCY</span></div></body></html>"""
P={
'rezultati':('R','Rezultati',[('Travel Centar Sarajevo: novi sajt travelcentar.ba',None),('Cijena „već od“ na svakoj ponudi',None),('Poziv i WhatsApp jednim dodirom',None),('Objave ponuda u istom stilu, s cijenom',None)],'PRIMJER RADA'),
'usluge':('U','Usluge i cijene',[('Analiza vaše firme','besplatno'),('Brzi popravak sajta','od 290 KM'),('Novi sajt','od 1.490 KM'),('Start · 8 objava, 4 Reelsa','690 KM/mj'),('Rast · 8 Reelsa, snimanje','1.290 KM/mj'),('Sistem · AI recepcija','2.490 KM/mj')],'MINIMALNO 3 MJESECA'),
'proces':('P','Kako radimo',[('Besplatna analiza: gdje gubite kupce',None),('Plan za mjesec oko vaših ponuda',None),('Snimanje, montaža, dizajn i tekst',None),('Ništa ne izlazi bez vašeg odobrenja',None),('Izvještaj: šta radi, šta mijenjamo',None)],'BEZ IZNENAĐENJA'),
'kontakt':('K','Kontakt',[('hello@nostria.agency',None),('WhatsApp +387 62 032 968',None),('nostria.agency',None),('Besplatna analiza: link u biu',None)],'ODGOVOR ZA 48 H'),
}
async def main():
    os.makedirs('hl',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        for k,v in P.items():
            open('hl/t.html','w').write(page(*v)); await pg.goto('file://'+os.path.abspath('hl/t.html')); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'hl/{k}.png')
        await b.close()
asyncio.run(main())
