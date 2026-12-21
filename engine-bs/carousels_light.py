import asyncio, os
from playwright.async_api import async_playwright
from reels import FONTS, img
SERIF = "CaronFix,Corm,Georgia,serif"; SANS = "Int,Arial,sans-serif"

def slide(theme, inner, n, total, foot="NOSTRIA.AGENCY"):
    dark = theme == "dark"
    bg, fg, gold, mute, rule = ("#0B0B0C","#EDEAE4","#C9B68C","#ABA79E","#46443F") if dark else ("#EDEAE4","#0B0B0C","#9C8452","#6B675F","#C9BFA9")
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:{bg};color:{fg};position:relative;overflow:hidden}}
.top{{position:absolute;top:80px;left:96px;right:96px;display:flex;justify-content:space-between;font:500 24px {SANS};letter-spacing:.3em;color:{mute}}}
.top b{{font:500 30px {SERIF};letter-spacing:.36em;color:{fg};font-weight:500}}
.wrap{{position:absolute;left:96px;right:96px;top:190px;bottom:180px}}
.k{{font:500 24px {SANS};letter-spacing:.3em;color:{mute};margin-bottom:28px}}
h1{{font:500 108px/1.0 {SERIF}}} h2{{font:500 84px/1.04 {SERIF}}} em{{font-style:italic;color:{gold}}}
p{{font:500 34px/1.45 {SANS};color:{mute}}}
.li{{display:flex;gap:28px;align-items:baseline;padding:26px 0;border-bottom:2px solid {rule};font:500 40px/1.25 {SANS}}}
.li i{{font:500 34px {SERIF};font-style:italic;color:{gold};min-width:56px}}
.foot{{position:absolute;left:96px;right:96px;bottom:90px;border-top:2px solid {rule};padding-top:26px;display:flex;justify-content:space-between;font:500 22px {SANS};letter-spacing:.24em;color:{mute}}}
.shot{{border-radius:28px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.25)}} .shot img{{width:100%;display:block}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>{n:02d} / {total:02d}</span></div><div class='wrap'>{inner}</div>
<div class='foot'><span>SARAJEVO</span><span>{foot}</span></div></body></html>"""

def li(items):
    return "".join(f"<div class='li'><i>{i+1:02d}</i><span>{t}</span></div>" for i, t in enumerate(items))

POSTS = {
 "1-ko-smo": [
  ("dark", "<div class='k'>AGENCIJA IZ SARAJEVA</div><h1>Vaša firma<br><em>gubi novac.</em><br>Mi nađemo gdje.</h1><p style='margin-top:60px'>I vratimo ga u prihod: više upita, više rezervacija, više prodaje.</p>"),
  ("light", "<div class='k'>GDJE FIRME GUBE NOVAC</div><h2>Pet mjesta gdje <em>kupac</em> ode.</h2><div style='margin-top:40px'>" + li(["Poruka ostane bez odgovora poslije radnog vremena","Instagram ne kaže cijenu ni kako naručiti","Dugme na sajtu ne radi","Sadržaj se gleda, a ne prodaje","Ručni posao pojede sate svaki dan"]) + "</div>"),
  ("dark", "<div class='k'>ŠTA RADIMO</div><h2>Jedan problem, <em>jedno rješenje.</em></h2><div style='margin-top:40px'>" + li(["Snimanje, Reels i objave koje prodaju","Instagram profil koji vodi do narudžbe","Sajt na kojem sve radi","AI recepcionist: odgovor u minuti, 0–24","Automatizacija ponuda, faktura i izvještaja"]) + "</div>"),
  ("light", "<div class='k'>KAKO RADIMO</div><h2>Prvo <em>pokažemo</em> gubitak, pa nudimo.</h2><div style='margin-top:40px'>" + li(["Besplatna analiza vaše firme","Brzi popravak od 290 KM","Mjesečna saradnja od 690 KM","Mjerimo upite i prodaju, ne lajkove"]) + "</div>"),
  ("dark", "<div class='k'>SLJEDEĆI KORAK</div><h1>Analiza vaše firme je <em>besplatna.</em></h1><p style='margin-top:60px'>Link u biu · hello@nostria.agency<br>+387 62 032 968</p>"),
 ],
 "2-travel-centar": [
  ("light", "<div class='k'>KLIJENT · TRAVEL CENTAR SARAJEVO</div><h1>Novi sajt.<br><em>Cijena</em> na prvi pogled.</h1><p style='margin-top:60px'>travelcentar.ba · sajt i društvene mreže radi Nostria.</p>"),
  ("dark", f"<div class='k'>PRIJE PRVOG SKROLA</div><div style='display:flex;gap:60px;align-items:flex-start'><div class='shot' style='width:420px'><img src='{img('tc/home.jpg')}'></div><div style='flex:1;padding-top:20px'><h2 style='font-size:68px'>Ko su, šta nude i <em>WhatsApp</em> jednim dodirom.</h2></div></div>"),
  ("light", f"<div class='k'>SVAKA PONUDA</div><div style='display:flex;gap:60px;align-items:flex-start'><div class='shot' style='width:420px'><img src='{img('tc/s2.jpg')}'></div><div style='flex:1;padding-top:20px'><h2 style='font-size:68px'>Cijena, datum i avio kompanija <em>odmah.</em></h2><p style='margin-top:30px;font-size:30px'>Bez „cijena na upit“. Kupac zna šta pita prije nego napiše poruku.</p></div></div>"),
  ("dark", "<div class='k'>ŠTA SMO PROMIJENILI</div><div style='margin-top:20px'>" + li(["Nov sajt na bosanskom, prilagođen telefonu","Cijena „već od“ na svakoj ponudi","Telefon, WhatsApp i Viber jednim dodirom","Redovne objave ponuda na Instagramu i Facebooku"]) + "</div>"),
  ("light", "<div class='k'>VAŠA FIRMA?</div><h1>Gdje <em>vaša</em> firma gubi kupce?</h1><p style='margin-top:60px'>Besplatna analiza · link u biu</p>"),
 ],
 "5-deset-mjesta": [
  ("light", "<div class='k'>BESPLATNO ZA FIRME U BiH</div><h1>Gdje vaša firma <em>gubi novac?</em></h1><p style='margin-top:60px'>10 mjesta koja provjerimo kao kupac, na telefonu.</p>"),
  ("dark", "<div class='k'>INSTAGRAM I PORUKE · 1–5</div>" + li(["Koliko kupac čeka odgovor na poruku","Odgovara li iko poslije 17 h i vikendom","Piše li u biu šta nudite i za koga","Vidi li se cijena ili barem „već od“","Vodi li link u biu do narudžbe"])),
  ("light", "<div class='k'>SAJT, GOOGLE I POSAO · 6–10</div>" + li(["Zove li broj, otvara li se WhatsApp","Radi li dugme za rezervaciju","Google profil: radno vrijeme, telefon, slike","Prodaje li vaš sadržaj ili se samo gleda","Koliko sati sedmično ode na ručni posao"])),
  ("dark", "<div class='k'>KAKO</div><h2>Za <em>48 h</em> dobijete listu.</h2><p style='margin-top:50px'>Šta vas košta kupaca i kako to popraviti. Svaka stavka sa slikom ekrana i prijedlogom. Popravite sami ili s nama.</p>"),
  ("light", "<div class='k'>PRIJAVA</div><h1>Link u <em>biu.</em></h1><p style='margin-top:60px'>Ili poruka na hello@nostria.agency</p>"),
 ],
}

async def main():
    os.makedirs("posts", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width":1080, "height":1350})
        for name, slides in [(k,v) for k,v in POSTS.items() if k=="5-deset-mjesta"]:
            for i, (th, inner) in enumerate(slides, 1):
                open("tmp_s.html", "w").write(slide(th, inner, i, len(slides)))
                await pg.goto(f"file://{os.path.abspath('tmp_s.html')}"); await pg.wait_for_timeout(350)
                await pg.screenshot(path=f"posts/{name}-{i}.png")
        await b.close()
asyncio.run(main())
