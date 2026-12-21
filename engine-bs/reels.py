import asyncio, os, subprocess, base64
from playwright.async_api import async_playwright

W = os.path.abspath(".")
FM = f"file://{W}/node_modules/@fontsource"
FONTS = f"""
@font-face{{font-family:'CaronFix';src:url({FM}/eb-garamond/files/eb-garamond-latin-ext-500-normal.woff2);font-weight:500;font-style:normal;unicode-range:U+0106-0107,U+010C-010D,U+0110-0111,U+0160-0161,U+017D-017E}}
@font-face{{font-family:'CaronFix';src:url({FM}/eb-garamond/files/eb-garamond-latin-ext-500-italic.woff2);font-weight:500;font-style:italic;unicode-range:U+0106-0107,U+010C-010D,U+0110-0111,U+0160-0161,U+017D-017E}}
@font-face{{font-family:'Corm';src:url({FM}/cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:'Corm';src:url({FM}/cormorant-garamond/files/cormorant-garamond-latin-ext-500-normal.woff2);font-weight:500;unicode-range:U+0100-024F}}
@font-face{{font-family:'Corm';src:url({FM}/cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2);font-weight:500;font-style:italic}}
@font-face{{font-family:'Corm';src:url({FM}/cormorant-garamond/files/cormorant-garamond-latin-ext-500-italic.woff2);font-weight:500;font-style:italic;unicode-range:U+0100-024F}}
@font-face{{font-family:'Int';src:url({FM}/inter/files/inter-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:'Int';src:url({FM}/inter/files/inter-latin-ext-500-normal.woff2);font-weight:500;unicode-range:U+0100-024F}}
@font-face{{font-family:'Int';src:url({FM}/inter/files/inter-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:'Int';src:url({FM}/inter/files/inter-latin-ext-600-normal.woff2);font-weight:600;unicode-range:U+0100-024F}}
"""
SERIF = "'CaronFix','Corm',Georgia,serif"
SANS = "'Int',Arial,sans-serif"

def img(path):
    return "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()

def scene(kicker, headline, shot, label, label_color="#C9B68C", overlay=""):
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;position:relative;overflow:hidden}}
.k{{position:absolute;top:250px;left:90px;right:90px;font:500 26px {SANS};letter-spacing:.3em;color:#ABA79E}}
.h{{position:absolute;top:300px;left:90px;right:90px;font:500 104px/1.0 {SERIF}}}
.h em{{font-style:italic;color:#C9B68C}}
.ph{{position:absolute;left:50%;top:535px;transform:translateX(-50%);width:480px;height:990px;border-radius:58px;background:#000;padding:13px;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 2px #2a2927}}
.sc{{width:100%;height:100%;border-radius:46px;overflow:hidden;position:relative;background:#fff}}
.sc img{{width:100%;display:block}}
.lab{{position:absolute;top:1555px;left:0;right:0;text-align:center;font:600 40px {SANS};color:{label_color}}}
</style></head><body>
<div class='k'>{kicker}</div><div class='h'>{headline}</div>
<div class='ph'><div class='sc'>{shot}{overlay}</div></div>
<div class='lab'>{label}</div></body></html>"""

def endcard():
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}
*{{margin:0;padding:0}}body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;display:flex;flex-direction:column;justify-content:center;padding:0 110px}}
.n{{font:500 40px {SERIF};letter-spacing:.36em;color:#C9B68C;margin-bottom:60px}}
.t{{font:500 100px/1.02 {SERIF}}}.t em{{font-style:italic;color:#C9B68C}}
.s{{font:500 34px/1.4 {SANS};color:#ABA79E;margin-top:50px}}</style></head><body>
<div class='n'>NOSTRIA</div><div class='t'>Svake sedmice<br>jedna <em>stvarna</em><br>greška.</div>
<div class='s'>Sajtovi iz Sarajeva, s imenom.<br>Pratite da vidite sljedeću.</div></body></html>"""

def cover(theme, kicker, l1, l2, shot):
    dark = theme == "dark"
    bg, fg, gold, mute, rule = ("#0B0B0C","#EDEAE4","#C9B68C","#ABA79E","#46443F") if dark else ("#EDEAE4","#0B0B0C","#9C8452","#6B675F","#C9BFA9")
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:{bg};color:{fg};position:relative}}
.N{{position:absolute;left:105px;top:331px;font:500 36px/1 {SERIF};letter-spacing:.36em}}
.R{{position:absolute;right:113px;top:338px;font:500 23px/1 {SANS};letter-spacing:.18em;color:#6B675F}}
.K{{position:absolute;left:105px;top:453px;font:500 25px/1 {SANS};letter-spacing:.335em;color:{mute}}}
.H{{position:absolute;left:105px;right:100px;top:520px;font:500 97px/.98 {SERIF}}}.H em{{font-style:italic;color:{gold}}}
.V{{position:absolute;left:104px;top:770px;width:871px;height:626px;overflow:hidden;border-radius:6px;background:#fff}}
.V img{{width:100%;display:block;margin-top:var(--off,0)}}
.L{{position:absolute;left:105px;right:112px;top:1460px;height:2px;background:{rule}}}
.F{{position:absolute;top:1496px;font:500 25px/1 {SANS};letter-spacing:.24em;color:{mute}}}
</style></head><body><div class='N'>NOSTRIA</div><div class='R'>REELS</div><div class='K'>{kicker}</div>
<div class='H'>{l1}<br>{l2}</div><div class='V'>{shot}</div><div class='L'></div>
<div class='F' style='left:105px'>STVARNE GREŠKE · SARAJEVO</div><div class='F' style='right:112px'>NOSTRIA.AGENCY</div></body></html>"""

TAP = "<div style='position:absolute;left:{x}%;top:{y}%;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;background:rgba(201,182,140,.55);border:3px solid #fff'></div>"
CROSS = "<div style='position:absolute;inset:0;background:rgba(11,11,12,.55);display:flex;align-items:center;justify-content:center'><div style='background:#fff;border-radius:22px;padding:26px 30px;font:600 30px Arial;color:#b3261e;text-align:center'>Tap na broj:<br>ništa se ne desi</div></div>"

def shot(p, top=0):
    return f"<img src='{img(p)}' style='margin-top:{top}px'>"

FIX = {
 "gigis": "<div style='padding:70px 26px 0;font-family:Arial;color:#111'><div style='font:600 34px Georgia'>Zakažite termin</div><div style='color:#888;font-size:17px;margin:6px 0 20px'>Alta Shopping Centar · Pon–Sub 9–22h</div>" + "".join(f"<div style='display:flex;justify-content:space-between;padding:14px 0;border-bottom:1px solid #eee;font-size:20px'><span>{a}</span><b>od XX KM</b></div>" for a in ["Šišanje i feniranje","Bojanje","Pramenovi"]) + "<div style='background:#111;color:#fff;border-radius:14px;padding:18px;text-align:center;font-weight:600;margin-top:22px;font-size:21px'>Izaberite termin</div><div style='font-size:14px;color:#999;margin-top:12px'>Cijene su primjer.</div></div>",
 "eurodental": "<div style='padding:70px 26px 0;font-family:Arial;color:#111'><div style='font:600 34px Georgia'>Zakažite pregled</div><div style='color:#888;font-size:17px;margin:6px 0 22px'>Pon–Pet 10–18h · Unitic</div><div style='background:#111;color:#fff;border-radius:14px;padding:20px;text-align:center;font-weight:600;font-size:22px'>Pozovi 061 513 456</div><div style='background:#25D366;color:#fff;border-radius:14px;padding:20px;text-align:center;font-weight:600;font-size:22px;margin-top:14px'>WhatsApp poruka</div><div style='background:#efe7da;border-radius:14px;padding:20px;text-align:center;font-weight:600;font-size:22px;margin-top:14px'>Upute do ordinacije</div></div>",
 "bodyart": "<div style='padding:70px 26px 0;font-family:Arial;color:#111'><div style='font:600 36px Georgia'>Lični trener</div><div style='color:#888;font-size:17px;margin:6px 0 20px'>Kolodvorska 12 · 23 godine sa vama</div><div style='background:#f5f1ea;border-radius:14px;padding:18px;font-size:19px'><b>Januarski start</b><br><span style='color:#555'>Prvi trening i procjena forme.</span></div><div style='background:#111;color:#fff;border-radius:14px;padding:20px;text-align:center;font-weight:600;font-size:22px;margin-top:20px'>Zakaži prvi trening</div><div style='font-size:14px;color:#999;margin-top:12px'>Tekst je primjer.</div></div>",
 "faubc": "<div style='padding:70px 26px 0;font-family:Arial;color:#111'><div style='font:500 38px Georgia'>Institut ljepote.</div>" + "".join(f"<div style='padding:16px 0;border-bottom:1px solid #eee'><div style='font-size:13px;color:#999;letter-spacing:1px'>{d}</div><div style='font-weight:700;font-size:21px;margin-top:4px'>{t}</div></div>" for d,t in [("NJEGA LICA · DECEMBAR 2026.","Zašto koži zimi treba više od kreme"),("LPG® · DECEMBAR 2026.","LPG tretman: šta očekivati prvi put"),("TROIAREUKE · NOVEMBAR 2026.","Pet tretmana, jedna filozofija njege")]) + "<div style='font-size:14px;color:#999;margin-top:12px'>Naslovi su primjer.</div></div>",
 "rentacarin": "<div style='padding:70px 26px 0;font-family:Arial;color:#111'><div style='font:600 34px Georgia'>Auto za aerodrom ili grad</div><div style='color:#888;font-size:17px;margin:6px 0 22px'>Dostupni 24/7</div><div style='background:#25D366;color:#fff;border-radius:14px;padding:20px;text-align:center;font-weight:600;font-size:22px'>WhatsApp: pošalji datume</div><div style='background:#7360f2;color:#fff;border-radius:14px;padding:20px;text-align:center;font-weight:600;font-size:22px;margin-top:14px'>Viber</div><div style='background:#111;color:#fff;border-radius:14px;padding:20px;text-align:center;font-weight:600;font-size:22px;margin-top:14px'>Pozovi 062 173 338</div></div>",
}

R = {
 "gigis": dict(k="HAIR BY GIGIS · SARAJEVO", h="„Zakaži termin“<br>vodi u <em>prazno.</em>",
   a=shot("shots/gigis_menu_hl.png")+TAP.format(x=31,y=34.5), la="Meni → Zakaži termin",
   b=shot("shots/gigis_404.png"), lb="Stranica ne postoji.", c="ivory",
   cov=("HAIR BY GIGIS · SARAJEVO","„Zakaži termin“","vodi u <em>prazno.</em>", shot("shots/gigis_menu_hl.png"))),
 "eurodental": dict(k="EURO DENTAL CENTAR · SARAJEVO", h="Tapnete broj.<br>Dobijete <em>404.</em>",
   a=shot("shots/eurodental_1.png")+TAP.format(x=50,y=50), la="Tap na „Kontaktirajte nas“",
   b=shot("shots/eurodental_2.png"), lb="Umjesto poziva: greška.", c="dark",
   cov=("EURO DENTAL CENTAR · SARAJEVO","Tapnete broj.","Dobijete <em>404.</em>", shot("shots/eurodental_2.png"))),
 "bodyart": dict(k="BODY ART FITNESS · SARAJEVO", h="Januar.<br>„Lični trener“: <em>404.</em>",
   a=shot("shots/bodyart_1.png")+TAP.format(x=19,y=50), la="Tap na „Lični trener“",
   b=f"<img src='{img('shots/bodyart_2.png')}' style='width:460%;margin-left:-10px'>", lb="Not Found. Stvarna stranica.", c="ivory",
   cov=("BODY ART FITNESS · SARAJEVO","Januar.","„Lični trener“: <em>404.</em>", shot("shots/bodyart_1.png"))),
 "faubc": dict(k="F&amp;A ULTRA BEAUTY CENTAR", h="Premium salon.<br>Tekst iz <em>2017.</em>",
   a=shot("shots/faubc_s0.png"), la="21.08.2017. · Latin demo tekst",
   b=shot("shots/faubc_s1.png"), lb="Iz WordPress teme, ne iz salona.", c="dark",
   cov=("F&amp;A ULTRA BEAUTY CENTAR","Premium salon.","Tekst iz <em>2017.</em>", shot("shots/faubc_s0.png",-1080))),
 "rentacarin": dict(k="RENT A CAR IN · SARAJEVO", h="Turist tapne broj.<br><em>Ništa.</em>",
   a=shot("shots/rentacarin_1.png")+TAP.format(x=50,y=15), la="Broj i Viber/WhatsApp",
   b=shot("shots/rentacarin_1.png")+CROSS, lb="Mora prepisivati ručno.", c="ivory",
   cov=("RENT A CAR IN · SARAJEVO","Turist tapne broj.","<em>Ništa.</em>", shot("shots/rentacarin_1.png"))),
}

async def render():
    os.makedirs("out", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        async def snap(html, path):
            f = f"{W}/tmp_render.html"; open(f,"w").write(html)
            await pg.goto("file://"+f); await pg.wait_for_timeout(400)
            await pg.evaluate("document.fonts.ready"); await pg.screenshot(path=path, type="jpeg", quality=95)
        await snap(endcard(), "out/end.jpg")
        for n, d in R.items():
            await snap(scene(d["k"], d["h"], d["a"], d["la"]), f"out/{n}_A.jpg")
            await snap(scene(d["k"], d["h"], d["b"], d["lb"], "#E9897A"), f"out/{n}_B.jpg")
            await snap(scene(d["k"], "Popravak:<br>jedan <em>dan</em> posla.", FIX[n], "Prijedlog Nostrije", "#9fc79a"), f"out/{n}_C.jpg")
            k, l1, l2, s = d["cov"]
            await snap(cover(d["c"], k, l1, l2, s), f"out/Nostria cover {n}.jpg")
        await b.close()

def sfx():
    if os.path.exists("out/sfx.wav"): return
    subprocess.run("ffmpeg -y -loglevel error "
      "-f lavfi -i 'sine=f=1800:d=0.05,volume=0.35' "
      "-f lavfi -i 'anoisesrc=d=0.35:c=pink:a=0.25,highpass=f=800,afade=t=in:d=0.15,afade=t=out:st=0.2:d=0.15' "
      "-f lavfi -i 'sine=f=1320:d=0.6,volume=0.3,afade=t=out:st=0.05:d=0.55' "
      "-filter_complex '[0]adelay=150|150[t];[1]asplit=2[w1][w2];[w1]adelay=2900|2900[a];[w2]adelay=5900|5900[b];[2]adelay=8950|8950[d];[t][a][b][d]amix=inputs=4:normalize=0,apad=whole_dur=10.5' "
      "-ar 44100 -ac 2 out/sfx.wav", shell=True, check=True)

def video(n):
    # A 0-3 (punch-in), B 3-6, C 6-9, end 9-10.5 ; 0.25s fades
    cmd = f"""ffmpeg -y -loglevel error
 -framerate 30 -loop 1 -t 3.25 -i out/{n}_A.jpg -framerate 30 -loop 1 -t 3.25 -i out/{n}_B.jpg -framerate 30 -loop 1 -t 3.25 -i out/{n}_C.jpg -framerate 30 -loop 1 -t 1.75 -i out/end.jpg -i out/sfx.wav
 -filter_complex "[0]scale=1080:1920,zoompan=z='if(lt(on,9),1.06-0.06*on/9,1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1[a];
 [1]scale=1080:1920,fps=30,setsar=1[b];[2]scale=1080:1920,fps=30,setsar=1[c];[3]scale=1080:1920,fps=30,setsar=1[d];
 [a][b]xfade=transition=slideleft:duration=0.25:offset=3[ab];[ab][c]xfade=transition=fade:duration=0.25:offset=6[abc];[abc][d]xfade=transition=fade:duration=0.25:offset=9,format=yuv420p[v]"
 -map "[v]" -map 4:a -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 160k -shortest -movflags +faststart "out/Nostria reel {n}.mp4" """
    subprocess.run(" ".join(cmd.split()), shell=True, check=True)

if __name__ == "__main__":
    asyncio.run(render()); sfx()
    for n in R: video(n)
    print("done")
