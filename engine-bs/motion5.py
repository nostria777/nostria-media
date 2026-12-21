import asyncio, os, glob, subprocess, shutil, json, sys, base64
from playwright.async_api import async_playwright
from reels import FONTS
SERIF = "CaronFix,Corm,Georgia,serif"; SANS = "Int,Arial,sans-serif"
W = os.path.abspath("."); FPS = 30
RIPPLE = open("motion.py").read().split('RIPPLE = """')[1].split('"""')[0]
b64 = lambda p: "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()
VP = "<meta name='viewport' content='width=device-width,initial-scale=1'>"
BTN = "display:flex;align-items:center;justify-content:center;gap:10px;border-radius:12px;padding:16px;font:700 18px Arial;margin:0 20px 11px"

def page(hdr, body, bg="#fff"):
    return f"<html><head><meta charset='utf-8'>{VP}</head><body style='margin:0;background:{bg};font-family:Georgia,serif;color:#222'><img src='{b64(hdr)}' style='width:390px;display:block'>{body}</body></html>"

def call_screen(name, num):
    return f"<html><head>{VP}</head><body style='margin:0;height:844px;background:linear-gradient(#2b3a2f,#0f1612);color:#fff;font-family:-apple-system,Arial;text-align:center'><div style='padding-top:230px;font-size:17px;opacity:.75'>poziv…</div><div style='font-size:30px;margin-top:10px'>{name}</div><div style='font-size:18px;opacity:.75;margin-top:8px'>{num}</div><div style='margin:300px auto 0;width:74px;height:74px;border-radius:50%;background:#e5484d'></div></body></html>"

CFG = {
 "bodyart": dict(
   kicker="BODY ART FITNESS · SARAJEVO",
   heads=("Januar, a „Lični trener“ je |404.", "Tap na |„Lični trener“.", "Isti tap. |Prvi trening."),
   labels=("bodyart.ba", "Stvarna stranica: Not Found", "Naš prijedlog za Body Art"),
   a=dict(src="cap_bodyart/result.jpg", scale=3.2, origin="0% 0%", stamp="404 · Not Found"),
   b_origin="20% 50%",
   concept=lambda: page("cap_bodyart/hdr.png", f"""<div style='padding:26px 20px 6px'><div style='font:13px Arial;letter-spacing:2px;color:#2B378D'>23 GODINE SA VAMA</div><div style='font:700 30px Georgia;margin-top:6px'>Lični trener</div><div style='font:15px Arial;color:#666;margin-top:6px'>Kolodvorska 12 · 2,5 h besplatnog parkinga za članove</div></div>
<div style='margin:16px 20px;padding:16px;border-radius:12px;background:#eef0fb;font:15px/1.5 Arial'><b>Januarski start</b><br>Prvi trening i procjena forme s trenerom.</div>
<div style='padding:0 20px 12px;font:15px/1.9 Arial'>✓ Plan treninga po vašem cilju<br>✓ Praćenje napretka<br>✓ Termini prilagođeni vama</div>
<div id='go' style='{BTN};background:#2B378D;color:#fff'>Zakaži prvi trening</div><div style='{BTN};background:#fff;color:#333;border:1.5px solid #e6e6e6'>📞 061 182 170</div>"""),
   final=lambda: call_screen("Body Art Fitness", "061 182 170"),
   end=("Tapnite danas|svaki link na sajtu.|Traje minut."),
 ),
 "gigis": dict(
   kicker="HAIR BY GIGIS · ALTA, SARAJEVO",
   heads=("„Zakaži termin“ vodi u |prazno.", "Meni → |Zakaži termin.", "Isti tap. |Termin zakazan."),
   labels=("hairbygigis.com", "Stranica ne postoji (404)", "Naš prijedlog za Hair by Gigis"),
   a=dict(src="cap_gigis/result.jpg", scale=1, origin="50% 50%", stamp="Stranica ne postoji"),
   b_origin="30% 35%",
   concept=lambda: page("cap_gigis/hdr.png", f"""<div style='background:#111;color:#eee;padding:24px 20px 30px;min-height:700px'><div style='font:13px Arial;letter-spacing:2px;color:#b8b04a'>ALTA SHOPPING CENTAR</div><div style='font:30px Georgia;margin:6px 0 4px'>Zakažite termin</div><div style='font:14px Arial;color:#999'>Pon–Sub 9–22h · Ned 11–19h</div>
<div style='font:13px Arial;color:#999;margin:22px 0 10px'>DAN</div><div style='display:flex;gap:8px'>{''.join(f"<div style='flex:1;text-align:center;padding:10px 0;border-radius:10px;border:1px solid #333;font:14px Arial;{'background:#817B1D;color:#fff;border-color:#817B1D' if i==1 else ''}'>{d}</div>" for i,d in enumerate(['Pon','Uto','Sri','Čet']))}</div>
<div style='font:13px Arial;color:#999;margin:20px 0 10px'>VRIJEME</div><div style='display:grid;grid-template-columns:repeat(3,1fr);gap:8px'>{''.join(f"<div style='text-align:center;padding:10px 0;border-radius:10px;border:1px solid #333;font:14px Arial;{'background:#817B1D;color:#fff;border-color:#817B1D' if t=='11:00' else ''}'>{t}</div>" for t in ['10:00','11:00','12:30','15:00','17:30','19:00'])}</div>
<div id='go' style='{BTN};margin:26px 0 0;background:#817B1D;color:#fff'>Potvrdi termin</div></div>""", bg="#111"),
   final=lambda: f"<html><head>{VP}</head><body style='margin:0;height:844px;background:#111;color:#eee;font-family:Arial;text-align:center'><img src='{b64('cap_gigis/hdr.png')}' style='width:390px;display:block'><div style='margin:150px auto 0;width:90px;height:90px;border-radius:50%;background:#817B1D;color:#fff;font:700 54px/90px Arial'>✓</div><div style='font:28px Georgia;margin-top:24px'>Termin zakazan</div><div style='font:15px;color:#999;margin-top:8px'>Utorak u 11:00 · potvrda na SMS</div></body></html>",
   end=("Otvorite danas|svoj meni na telefonu.|Tapnite sve."), nook=True,
 ),
 "faubc": dict(
   kicker="F&amp;A ULTRA BEAUTY CENTAR · OD 2004.",
   heads=("Premium salon. Tekst iz |2017.", "„Institut ljepote“ na |početnoj.", "Isti dio. |Vaše priče."),
   labels=("faubc.ba", "Demo članci iz WordPress teme", "Naš prijedlog za F&amp;A"),
   a=dict(src="cap_faubc/hit.jpg", scale=1.5, origin="0% 10%", stamp="21.08.2017. · Latin"),
   b_origin="0% 40%",
   concept=lambda: page("cap_faubc/hdr.png", """<div style='padding:30px 20px'><div style='font:12px Arial;letter-spacing:2px;color:#999'>ZNANJE KOJE NJEGUJE</div><div style='font:34px Georgia;margin:8px 0 18px'>Institut <i style='color:#852B2D'>ljepote.</i></div>"""
     + "".join(f"<div style='padding:14px 0;border-bottom:1px solid #e9e4da'><div style='font:11px Arial;letter-spacing:1.5px;color:#999'>{d}</div><div style='font:19px Georgia;margin-top:6px'>{t}</div></div>" for d,t in [("NJEGA LICA · DECEMBAR 2026.","Zašto koži zimi treba više od kreme"),("LPG® · DECEMBAR 2026.","LPG tretman: šta očekivati prvi put"),("TROIAREUKE · NOVEMBAR 2026.","Pet tretmana, jedna filozofija njege")])
     + f"<div id='go' style='{BTN};margin:24px 0 0;background:#852B2D;color:#fff'>Zakažite konsultacije</div></div>", bg="#F8F7F2"),
   final=None,
   end=("Pročitajte danas|svoju početnu stranu|kao gost."),
 ),
 "rentacarin": dict(
   kicker="RENT A CAR IN · SARAJEVO",
   heads=("Turist tapne broj. |Ništa.", "Broj i |Viber/WhatsApp.", "Jedan tap. |WhatsApp."),
   labels=("rentacarin.ba", "Broj se ne može tapnuti", "Naš prijedlog za Rent a Car IN"),
   a=dict(src="cap_rentacarin/hit.jpg", scale=1.25, origin="50% 0%", stamp="Tap: ništa se ne desi"),
   b_origin="50% 8%",
   concept=lambda: page("cap_rentacarin/hdr.png", f"""<div style='padding:26px 20px 8px'><div style='font:700 28px Arial'>Auto za aerodrom ili grad</div><div style='font:15px Arial;color:#666;margin-top:6px'>Dostupni 24/7 · Sarajevo</div></div><div style='height:14px'></div>
<div id='go' style='{BTN};background:#25D366;color:#fff'>💬 WhatsApp: pošalji datume</div><div style='{BTN};background:#7360f2;color:#fff'>Viber</div><div style='{BTN};background:#111;color:#FFD800'>📞 Pozovi 062 173 338</div>"""),
   final=lambda: f"<html><head>{VP}</head><body style='margin:0;height:844px;background:#efe7de;font-family:Arial'><div style='background:#075E54;color:#fff;padding:52px 16px 14px;font:600 18px Arial'>Rent a Car IN Sarajevo</div><div style='margin:20px 14px 0 70px;background:#dcf8c6;border-radius:12px;padding:12px;font:16px/1.4 Arial'>Pozdrav! Treba mi auto od 3. do 7. januara, preuzimanje na aerodromu.</div><div style='font:11px Arial;color:#888;text-align:right;margin:4px 16px'>poruka spremna za slanje</div></body></html>",
   end=("Tapnite danas|svoj broj na sajtu.|Traje 5 sekundi."),
 ),
}

def html(c, k):
    B = [f"file://{W}/{p}" for p in sorted(glob.glob(f"cap_{k}/B/*.jpg"))]
    B = B[-40:]
    C = [f"file://{W}/{p}" for p in sorted(glob.glob(f"rv_{k}/C/*.jpg"))]
    a = c["a"]; h1, h2, h3 = c["heads"]; l1, l2, l3 = c["labels"]; e1, e2, e3 = c["end"].split("|")
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:#0B0B0C;overflow:hidden;position:relative;color:#EDEAE4}}
.k{{position:absolute;top:226px;left:80px;font:500 24px {SANS};letter-spacing:.3em;color:#ABA79E}}
.h{{position:absolute;top:268px;left:80px;right:60px;font:500 86px/1.0 {SERIF}}}
.h span{{display:inline-block;margin-right:.22em}} .h .g{{font-style:italic;color:#C9B68C}}
#ph{{transform-origin:50% 0%;position:absolute;left:295px;top:470px;width:490px;height:1060px;border-radius:48px;box-shadow:0 0 0 13px #000,0 0 0 15px #2a2927,0 40px 90px rgba(0,0,0,.6);overflow:hidden;background:#fff}}
#ph img,.lay{{position:absolute;left:0;top:0;width:490px;height:1060px;object-fit:cover}}
#a{{transform-origin:{a['origin']};transform:scale({a['scale']})}}
.stamp{{position:absolute;left:50%;top:46%;transform:translate(-50%,-50%) rotate(-4deg);background:#e5484d;color:#fff;font:700 30px {SANS};padding:14px 22px;border-radius:12px;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.35)}}
.lab{{position:absolute;top:1572px;left:0;right:0;text-align:center;font:600 36px {SANS}}}
#flash{{position:absolute;inset:0;background:#e5484d;opacity:0}}
#ok{{position:absolute;left:50%;top:50%;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%;background:#2fbf71;color:#fff;font:700 90px/150px Arial;text-align:center;transform:scale(0)}}
#end{{position:absolute;inset:0;padding:0 100px;display:flex;flex-direction:column;justify-content:center;opacity:0}}
#end .t{{font:500 92px/1.05 {SERIF}}} #end .t em{{font-style:italic;color:#C9B68C}}
.nb{{position:absolute;top:118px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font:500 22px {SANS};letter-spacing:.22em;color:#6B675F;z-index:9}} .nb b{{font:500 34px {SERIF};letter-spacing:.36em;color:#EDEAE4;font-weight:500}}
#end .btn{{margin-top:44px;align-self:flex-start;background:#C9B68C;color:#0B0B0C;font:600 30px {SANS};letter-spacing:.18em;padding:26px 42px;border-radius:999px}} #end .kk{{font:500 24px {SANS};letter-spacing:.3em;color:#ABA79E;margin-bottom:26px}}
#end .s{{font:500 34px/1.45 {SANS};color:#ABA79E;margin-top:56px}} #end .n{{font:500 34px {SERIF};letter-spacing:.36em;color:#C9B68C;margin-top:70px}}
</style></head><body>
<div class='k' id='k'>{c['kicker']}</div><div class='h' id='h1'></div><div class='h' id='h2'></div><div class='h' id='h3'></div>
<div id='ph'><div class='lay' style='overflow:hidden;background:#fff'><img id='a' src='file://{W}/{a['src']}'><div class='stamp' id='st'>{a['stamp']}</div></div><div id='flash'></div>
<div class='lay' id='bw' style='overflow:hidden'><img id='b'></div><img id='c'><img id='fin'><div id='ok'>✓</div></div>
<div class='lab' id='l1' style='color:#E9897A'>{l1}</div><div class='lab' id='l2' style='color:#ABA79E'>{l2}</div><div class='lab' id='l3' style='color:#9fc79a'>{l3}</div>
<div class='nb'><b>NOSTRIA</b><span>GREŠKA → PRIJEDLOG</span></div><div id='end'><div class='kk'>VAŠA FIRMA?</div><div class='t'><div>Gdje <em>vaša</em> firma</div><div>gubi kupce?</div></div><div class='s'>{e1} {e2} {e3}<br><span style="color:#EDEAE4">Ili pošaljite link: besplatna analiza za 48 h.</span></div><div class='btn'>LINK U BIU</div></div>
<script>
const NOOK={json.dumps(bool(c.get('nook')))}, B={json.dumps(B)}, C={json.dumps(C)}, FIN={json.dumps(f"file://{W}/rv_{k}/fin.jpg" if c['final'] else "")};
const heads={{h1:{json.dumps(h1)},h2:{json.dumps(h2)},h3:{json.dumps(h3)}}};
for(const [id,t] of Object.entries(heads)){{const [x,g]=t.split('|');document.getElementById(id).innerHTML=x.trim().split(' ').map(w=>`<span>${{w}}</span>`).join('')+g.trim().split(' ').map(w=>`<span class=g>${{w}}</span>`).join('')}}
const cl=(x)=>Math.max(0,Math.min(1,x)), ease=(x)=>{{x=cl(x);return 1-Math.pow(1-x,3)}}, io=(x)=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}};
function words(id,tin,tout,t){{[...document.querySelectorAll('#'+id+' span')].forEach((s,i)=>{{const a=ease((t-tin-i*0.045)/0.28),o=io((t-tout)/0.22);s.style.opacity=a*(1-o);s.style.transform=`translateY(${{(1-a)*44-o*30}}px)`}})}}
function lab(id,tin,tout,t){{const e=document.getElementById(id),a=ease((t-tin)/0.25),o=cl((t-tout)/0.15);e.style.opacity=a*(1-o);e.style.transform=`translateY(${{(1-a)*20}}px)`}}
const T1=1.75,T2=T1+0.32+B.length/30+0.15,TC=T2+0.3+C.length/30,T3=TC+(FIN?1.3:0.9);
window.DUR=T3+2.8;
window.render=function(t){{
 words('h1',-1,T1,t); words('h2',T1+0.12,T2,t); words('h3',T2+0.12,T3-0.1,t);
 lab('l1',0.3,T1,t); lab('l2',T1+0.2,T2,t); lab('l3',T2+0.2,T3-0.1,t);
 const ph=document.getElementById('ph'); let s=1+0.08*(1-ease(t/0.35)); let sx=0; if(t>0.25&&t<0.65) sx=Math.sin((t-0.25)*70)*10*(1-(t-0.25)/0.4);
 const ex=io((t-T3+0.1)/0.35); s*=1-0.25*ex; ph.style.transform=`translateX(${{sx}}px) scale(${{s}})`; ph.style.opacity=1-ex;
 document.getElementById('flash').style.opacity=(t>0.25&&t<0.7)?0.25*Math.sin(Math.PI*(t-0.25)/0.45):0;
 const st=document.getElementById('st'), sa=ease((t-0.3)/0.25); st.style.opacity=sa; st.style.transform=`translate(-50%,-50%) rotate(-4deg) scale(${{1.4-0.4*sa}})`;
 const bw=document.getElementById('bw'),b=document.getElementById('b'); const pb=io((t-T1)/0.32); bw.style.display=t>T1?'block':'none';
 const bi=Math.min(B.length-1,Math.max(0,Math.floor((t-T1-0.32)*30))); b.src=B[bi];
 const z=1+0.4*io((t-T1-0.2-(B.length/30)*0.45)/0.8); b.style.transform=`scale(${{z}})`; b.style.transformOrigin={json.dumps(c['b_origin'])};
 const c=document.getElementById('c'); const pc=io((t-T2)/0.3); c.style.display=t>T2?'block':'none'; c.style.transform=`translateX(${{(1-pc)*490}}px)`;
 bw.style.transform=`translateY(${{(1-pb)*1060}}px) translateX(${{-pc*490}}px)`;
 const ci=Math.min(C.length-1,Math.max(0,Math.floor((t-T2-0.3)*30))); c.src=C[ci];
 const f=document.getElementById('fin'); if(FIN){{f.src=FIN; const pk=io((t-TC)/0.3); f.style.display=t>TC?'block':'none'; f.style.transform=`translateY(${{(1-pk)*1060}}px)`;}} else f.style.display='none';
 const q=NOOK?-1:t-TC-(FIN?0.45:0.1); document.getElementById('ok').style.transform=`scale(${{q<0?0:q<0.18?q/0.18*1.15:1.15-0.15*cl((q-0.18)/0.12)}})`;
 const en=document.getElementById('end'); en.style.opacity=cl((t-T3)/0.2);
 [...en.querySelectorAll('.kk,.t>div,.s,.btn')].forEach((d,i)=>{{const a=ease((t-T3-0.05-i*0.12)/0.35);d.style.opacity=a;d.style.transform=`translateY(${{(1-a)*50}}px)`}});
 document.getElementById('k').style.opacity=1-ex;
 return [T1,T2,TC,T3,window.DUR,B.length];
}};
</script></body></html>"""

async def build(k):
    c = CFG[k]; out = f"rv_{k}"
    if os.path.exists(out): shutil.rmtree(out)
    os.makedirs(f"{out}/C"); os.makedirs(f"{out}/F")
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        ctx = await br.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg = await ctx.new_page()
        await pg.set_content(c["concept"]()); await pg.wait_for_timeout(400)
        n = 0
        async def snap(m):
            nonlocal n
            for _ in range(m):
                await pg.screenshot(path=f"{out}/C/{n:04d}.jpg", type="jpeg", quality=90); n += 1
        await snap(20)
        pos = await pg.evaluate("(()=>{const r=document.getElementById('go').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        for i in range(10):
            await pg.evaluate(f"({RIPPLE})([{pos[0]},{pos[1]},{i/9}])"); await snap(1)
        if c["final"]:
            await pg.set_content(c["final"]()); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{out}/fin.jpg", type="jpeg", quality=90)
        comp = await br.new_page(viewport={"width":1080, "height":1920})
        open(f"{out}/c.html", "w").write(html(c, k))
        await comp.goto(f"file://{W}/{out}/c.html"); await comp.wait_for_timeout(800); await comp.evaluate("document.fonts.ready")
        times = await comp.evaluate("render(0)")
        dur = times[4]; N = int(dur*FPS)
        for i in range(N):
            await comp.evaluate(f"render({i/FPS})")
            await comp.evaluate("Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=r;i.onerror=r})))")
            await comp.screenshot(path=f"{out}/F/{i:04d}.jpg", type="jpeg", quality=88)
        await br.close()
    T1, T2, TC, T3, DUR, BL = times
    tapB = T1 + 0.32 + (BL - 14)/30; tapC = T2 + 0.3 + 20/30; ok = TC + (0.45 if c["final"] else 0.1)
    ms = lambda t: max(0, int(t*1000))
    subprocess.run("ffmpeg -y -loglevel error "
      "-f lavfi -i 'sine=f=150:d=0.4,volume=0.55,afade=t=out:st=0.1:d=0.3' -f lavfi -i 'sine=f=1800:d=0.05,volume=0.45' "
      "-f lavfi -i 'anoisesrc=d=0.3:c=pink:a=0.28,highpass=f=900,afade=t=in:d=0.12,afade=t=out:st=0.15:d=0.15' "
      "-f lavfi -i 'sine=f=660:d=0.7,volume=0.25,afade=t=out:st=0.25:d=0.45' -f lavfi -i 'sine=f=1320:d=0.5,volume=0.2,afade=t=out:st=0.1:d=0.4' "
      "-f lavfi -i 'sine=f=990:d=0.9,volume=0.2,afade=t=out:st=0.3:d=0.6' "
      f"-filter_complex '[0]adelay=250|250[e];[1]asplit=2[a1][a2];[a1]adelay={ms(tapB)}|{ms(tapB)}[t1];[a2]adelay={ms(tapC)}|{ms(tapC)}[t2];"
      f"[2]asplit=3[w1][w2][w3];[w1]adelay={ms(T1)}|{ms(T1)}[x1];[w2]adelay={ms(T2)}|{ms(T2)}[x2];[w3]adelay={ms(T3)}|{ms(T3)}[x3];"
      f"[3]adelay={ms(TC)}|{ms(TC)}[c];[4]adelay={ms(ok)}|{ms(ok)}[o];[5]adelay={ms(T3+0.2)}|{ms(T3+0.2)}[d];"
      f"[e][t1][t2][x1][x2][x3][c][o][d]amix=inputs=9:normalize=0,apad=whole_dur={DUR}' -ar 44100 -ac 2 {out}/a.wav", shell=True, check=True)
    subprocess.run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {out}/F/%04d.jpg -i {out}/a.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart 'out/Nostria reel {k}.mp4'", shell=True, check=True)
    print(k, round(DUR, 2))

for k in (sys.argv[1:] or CFG):
    asyncio.run(build(k))
