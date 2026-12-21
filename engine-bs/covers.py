import asyncio,os
from playwright.async_api import async_playwright
from carousels import slide, SERIF, SANS
from reels import img
phone=lambda src,w,extra='': f"<div style='width:{w}px;border:12px solid #1d1d1f;border-radius:{int(w*0.14)}px;overflow:hidden;background:#000;box-shadow:0 40px 80px rgba(0,0,0,.45);{extra}'><img src='{img(src)}' style='width:100%;display:block'></div>"
# 1 Rezultat (dark)
rez=f"""<div class='k'>REZULTAT · TRAVEL CENTAR SARAJEVO</div>
<h2 style='font-size:92px'>4,5× više <em>ljudi</em><br>za mjesec dana.</h2>
<div style='display:flex;gap:28px;margin-top:46px'>
 <div style='flex:1;border:2px solid #46443F;border-radius:24px;padding:30px 32px'><div style='font:500 96px/1 {SERIF};color:#C9B68C'>+349%</div><div style='font:500 28px/1.3 {SANS};margin-top:12px'>različitih ljudi<br>vidjelo profil</div></div>
 <div style='flex:1;border:2px solid #46443F;border-radius:24px;padding:30px 32px'><div style='font:500 96px/1 {SERIF};color:#C9B68C'>+259%</div><div style='font:500 28px/1.3 {SANS};margin-top:12px'>pregleda od ljudi<br>koji ih ne prate</div></div>
</div>
<div style='margin-top:26px;border-radius:24px;overflow:hidden;border:2px solid #26252a'><img src='{img('tc/graph.jpg')}' style='width:100%;display:block'></div>
"""
# 2 Deset mjesta (light) — phone checklist
items=[("Odgovor poslije 17 h",0),("Cijena vidljiva na profilu",0),("Link u biu vodi do narudžbe",1),("Broj se može dodirnuti",0),("Dugme za rezervaciju radi",0),("Google: telefon, sati rada",1),("WhatsApp jednim dodirom",0)]
rows=''.join(f"<div style='display:flex;align-items:center;gap:18px;padding:13px 0;border-bottom:1px solid #2a2a2c'><span style='width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 22px {SANS};background:{'#1f3d2b' if ok else '#4a1f1f'};color:{'#6fd39a' if ok else '#ff7a7a'}'>{'✓' if ok else '✕'}</span><span style='font:500 24px/1.25 {SANS};color:#EDEAE4'>{t}</span></div>" for t,ok in items)
deset=f"""<div class='k'>BESPLATNO ZA FIRME U BiH</div>
<h2 style='font-size:92px'>Gdje vaša firma<br><em>gubi novac?</em></h2>
<div style='display:flex;gap:44px;margin-top:44px;align-items:flex-start'>
 <div style='width:470px;border:12px solid #1d1d1f;border-radius:64px;background:#0d0d0f;padding:34px 30px 22px;box-shadow:0 40px 80px rgba(0,0,0,.25)'>
  <div style='font:500 20px {SANS};letter-spacing:.22em;color:#8a867e'>ANALIZA · VAŠA FIRMA</div>
  <div style='font:500 40px {SERIF};color:#EDEAE4;margin:10px 0 12px'>5 od 7 mjesta <em style="color:#C9B68C">curi</em></div>{rows}</div>
 <div style='flex:1;padding-top:30px'><div style='font:500 150px/1 {SERIF};font-variant-numeric:lining-nums;font-feature-settings:"lnum";color:#9C8452'>10</div><p style='margin-top:14px'>mjesta koja provjerimo kao kupac, na telefonu.</p><p style='margin-top:30px;color:#0B0B0C'>Lista za 48 h.<br>Besplatno.</p></div>
</div>"""
# 3 Ko smo (dark) — real work phones
ko=f"""<div class='k'>MARKETING AGENCIJA · SARAJEVO</div>
<h2 style='font-size:92px'>Vaša firma <em>gubi novac.</em><br>Mi nađemo gdje.</h2>
<div style='position:relative;height:600px;margin-top:30px'>
 <div style='position:absolute;left:30px;top:40px;transform:rotate(-6deg)'>{phone('tc/home.jpg',300)}</div>
 <div style='position:absolute;left:300px;top:0'>{phone('tc/s2.jpg',300)}</div>
 <div style='position:absolute;left:570px;top:40px;transform:rotate(6deg)'>{phone('tc/s1.jpg',300)}</div>
</div>"""
S=[('4-rezultat-tc-1','dark',rez,5),('5-deset-mjesta-1','light',deset,5),('1-ko-smo-1','dark',ko,5)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for name,th,inner,tot in S:
            open('tmp_s.html','w').write(slide(th,inner,1,tot))
            await pg.goto('file://'+os.path.abspath('tmp_s.html')); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'posts/{name}.png')
        await b.close()
asyncio.run(main())
