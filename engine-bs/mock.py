import asyncio, html
from playwright.async_api import async_playwright

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:#141312;font-family:'Helvetica Neue',Arial,sans-serif;color:#EDE6DA;padding:70px 64px;display:flex;flex-direction:column}
.brand{font-size:22px;letter-spacing:6px;color:#b9ad98}
h1{font-family:Georgia,serif;font-weight:400;font-size:56px;line-height:1.1;margin:22px 0 10px}
h1 em{font-style:italic;color:#d8b98a}
.sub{font-size:24px;color:#b9ad98;margin-bottom:40px}
.row{display:flex;gap:56px;justify-content:center;flex:1}
.col{display:flex;flex-direction:column;align-items:center;gap:18px}
.tag{font-size:22px;letter-spacing:4px}
.tag.b{color:#e07a6a}.tag.a{color:#9fc79a}
.phone{width:400px;height:800px;border-radius:52px;background:#000;padding:14px;box-shadow:0 20px 60px rgba(0,0,0,.5)}
.screen{width:100%;height:100%;border-radius:40px;overflow:hidden;background:#fff;color:#111;position:relative;font-size:18px}
.bar{height:44px;background:#f2f2f2;display:flex;align-items:center;justify-content:center;font-size:14px;color:#666}
.p{padding:22px}
.foot{margin-top:30px;font-size:20px;color:#8f8676;text-align:center}
"""

def page(title_html, sub, before, after, note):
    return f"""<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class='brand'>NOSTRIA AGENCY</div>
<h1>{title_html}</h1><div class='sub'>{sub}</div>
<div class='row'>
 <div class='col'><div class='tag b'>SADA</div><div class='phone'><div class='screen'>{before}</div></div></div>
 <div class='col'><div class='tag a'>PRIJEDLOG</div><div class='phone'><div class='screen'>{after}</div></div></div>
</div><div class='foot'>{note}</div></body></html>"""

def err404(url, msg="Page not found"):
    return f"""<div class='bar'>{url}</div><div class='p' style='padding-top:200px;text-align:center'>
<div style='font-size:90px;font-weight:700;color:#ccc'>404</div>
<div style='font-size:24px;margin-top:10px'>{msg}</div>
<div style='font-size:16px;color:#888;margin-top:14px'>Stranica koju tražite ne postoji.</div></div>"""

def btn(t, bg="#111", fg="#fff"):
    return f"<div style='background:{bg};color:{fg};border-radius:14px;padding:16px;text-align:center;font-weight:600;margin-top:12px'>{t}</div>"

sites = []

# 1 Hair by Gigis
sites.append(("gigis", page(
 "Hair by Gigis:<br><em>Cjenovnik</em> i <em>Zakaži termin</em> u meniju vode na grešku",
 "hairbygigis.com · provjereno 18.12.2026.",
 err404("hairbygigis.com/zakazivanje"),
 f"""<div class='bar'>hairbygigis.com/cjenovnik</div><div class='p'>
<div style='font-family:Georgia;font-size:30px'>Cjenovnik</div>
<div style='color:#888;font-size:14px;margin:4px 0 16px'>Alta Shopping Centar · Pon–Sub 9–22h</div>
{''.join(f"<div style='display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid #eee'><span>{a}</span><b>{b}</b></div>" for a,b in [("Šišanje i feniranje","od XX KM"),("Bojanje","od XX KM"),("Pramenovi","od XX KM"),("Svečana frizura","od XX KM")])}
{btn("Zakaži termin online")}{btn("Pozovi 033 202 202","#efe7da","#111")}
<div style='font-size:12px;color:#999;margin-top:14px'>Cijene su primjer, upisuju se vaše.</div></div>""",
 "Dugme BOOK NOW radi, ali „Zakaži termin“ u meniju i „Cjenovnik“ vode na grešku.")))

# 2 FAUBC
post = lambda d,t,x: f"<div style='padding:12px 0;border-bottom:1px solid #eee'><div style='font-size:12px;color:#999;letter-spacing:1px'>{d}</div><div style='font-weight:700;margin:4px 0'>{t}</div><div style='font-size:14px;color:#666'>{x}</div></div>"
sites.append(("faubc", page(
 "F&amp;A Ultra Beauty Centar:<br>„Institut ljepote“ prikazuje <em>demo tekst iz 2017.</em>",
 "faubc.ba · početna stranica · provjereno 18.12.2026.",
 f"""<div class='bar'>faubc.ba</div><div class='p'><div style='font-family:Georgia;font-size:26px;margin-bottom:6px'>Institut ljepote.</div>
{post("CARE ESSENTIALS · 21.08.2017.","How to strengthen brittle nails naturally","Vulputate tempus fusce ultricies suspendisse, ut imperdiet praesent etiam…")}
{post("INTERESTING TO KNOW · 21.08.2017.","Your Best Manicure Tips","Egestas aut mi eu ac eu, augue nunc imperdiet turpis eget lectus…")}
{post("INTERESTING TO KNOW · 21.08.2017.","Organize Your Nail Polishes! 5 Creative Ways to Do It","Sit pretium egestas sapien sodales morbi, wisi pretium nec…")}</div>""",
 f"""<div class='bar'>faubc.ba</div><div class='p'><div style='font-family:Georgia;font-size:26px;margin-bottom:6px'>Institut ljepote.</div>
{post("NJEGA LICA · DECEMBAR 2026.","Zašto koži zimi treba više od kreme","Šta hladnoća radi koži i kako izgleda zimski protokol u našem salonu.")}
{post("LPG® · DECEMBAR 2026.","LPG tretman: šta očekivati na prvom terminu","Koliko traje, kako se pripremiti i kada se vide prvi rezultati.")}
{post("TROIAREUKE · NOVEMBAR 2026.","Pet tretmana, jedna filozofija njege","Kratki vodič kroz tretmane i za koga je koji namijenjen.")}
{btn("Zakaži konsultacije")}<div style='font-size:12px;color:#999;margin-top:12px'>Naslovi su primjer.</div></div>""",
 "Premium salon od 2004. godine, a na početnoj stoji Latin tekst iz WordPress teme.")))

# 3 Euro Dental
sites.append(("eurodental", page(
 "Euro Dental Centar:<br>klik na <em>broj telefona</em> otvara grešku 404",
 "eurodentalcentar.ba · provjereno 18.12.2026.",
 f"""<div class='bar'>eurodentalcentar.ba</div><div class='p'>
<div style='border:1px solid #eee;border-radius:14px;padding:18px;margin-top:20px'><div style='font-weight:700'>Kontaktirajte nas:</div><div>+387 61 513 456</div><div>+387 61 271 186</div></div>
<div style='text-align:center;font-size:40px;margin:16px 0'>&#8595;</div>
<div style='border:2px solid #e07a6a;border-radius:14px;padding:40px 18px;text-align:center'><div style='font-size:60px;font-weight:700;color:#ccc'>404</div><div>/contacts — stranica ne postoji</div></div>
<div style='font-size:13px;color:#999;margin-top:16px'>Isto važi za kutije s adresom i radnim vremenom.</div></div>""",
 f"""<div class='bar'>eurodentalcentar.ba</div><div class='p'>
<div style='font-family:Georgia;font-size:26px'>Zakažite pregled</div><div style='color:#888;font-size:14px;margin:4px 0 10px'>Pon–Pet 10–18h · Unitic, Fra Anđela Zvizdovića 1</div>
{btn("Pozovi 061 513 456")}{btn("WhatsApp poruka","#25D366")}{btn("Upute do ordinacije","#efe7da","#111")}
<div style='font-size:13px;color:#999;margin-top:16px'>Jedan dodir = poziv. Bez prepisivanja broja.</div></div>""",
 "Pacijent s telefona tapne broj da pozove, a dobije stranicu koja ne postoji.")))

# 4 Body Art
sites.append(("bodyart", page(
 "Body Art Fitness:<br><em>„Lični trener“</em> vodi na 404 Not Found",
 "bodyart.ba · provjereno 18.12.2026.",
 err404("bodyart.ba/personalni-treneri.html","Not Found"),
 f"""<div class='bar'>bodyart.ba/licni-trener</div><div class='p'>
<div style='font-family:Georgia;font-size:28px'>Lični trener</div><div style='color:#888;font-size:14px;margin:4px 0 14px'>Kolodvorska 12 · 23 godine sa vama · besplatan parking</div>
<div style='background:#f5f1ea;border-radius:14px;padding:16px'><b>Januarski start</b><div style='font-size:15px;color:#555;margin-top:6px'>Prvi trening i procjena forme s trenerom.</div></div>
{''.join(f"<div style='padding:10px 0;border-bottom:1px solid #eee'>{x}</div>" for x in ["Plan treninga po vašem cilju","Praćenje napretka svake sedmice","Termini prilagođeni vama"])}
{btn("Zakaži prvi trening")}{btn("Pozovi 061 182 170","#efe7da","#111")}<div style='font-size:12px;color:#999;margin-top:10px'>Tekst je primjer.</div></div>""",
 "Januar je mjesec kad ljudi traže trenera. Ova stranica je jedina koja tada ne radi.")))

# 5 Rent a Car IN
sites.append(("rentacarin", page(
 "Rent a Car IN Sarajevo:<br>broj i WhatsApp se <em>ne mogu tapnuti</em>",
 "rentacarin.ba · početna, flota i kontakt · provjereno 18.12.2026.",
 f"""<div class='bar'>rentacarin.ba/kontakt</div><div class='p'>
<div style='font-size:15px'>✆+ 387 62 173 338 / +387 61 699 692 VIBER/WHATSAPP</div>
<div style='margin-top:30px;border:2px dashed #e07a6a;border-radius:14px;padding:20px;text-align:center;color:#a33'>Tap na broj → ništa se ne desi.<br>Turist mora prepisati broj ručno.</div>
<div style='font-size:13px;color:#999;margin-top:16px'>Nijedan link za poziv, WhatsApp ili Viber na početnoj, floti ni kontaktu.</div></div>""",
 f"""<div class='bar'>rentacarin.ba</div><div class='p'>
<div style='font-family:Georgia;font-size:26px'>Auto za aerodrom ili grad</div><div style='color:#888;font-size:14px;margin:4px 0 12px'>Dostupni 24/7 · 365 dana</div>
<div style='border:1px solid #eee;border-radius:14px;padding:14px'><b>Model vozila</b><div style='color:#555'>od XX KM / dan</div></div>
{btn("WhatsApp: pošalji datume","#25D366")}{btn("Viber","#7360f2")}{btn("Pozovi 062 173 338")}
<div style='font-size:12px;color:#999;margin-top:10px'>Model i cijena su primjer.</div></div>""",
 "Turist na aerodromu piše jednim palcem. Ako ne može tapnuti, piše sljedećem rent-a-caru.")))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for name, h in sites:
            open(f"{name}.html","w").write(h)
            await pg.set_content(h)
            await pg.screenshot(path=f"Nostria mockup {name}.png")
        await b.close()
asyncio.run(main())
