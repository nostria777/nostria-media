import asyncio, os, glob, subprocess, shutil, json
from playwright.async_api import async_playwright
from reels import FONTS
SERIF = "CaronFix,Corm,Georgia,serif"; SANS = "Int,Arial,sans-serif"
W = os.path.abspath(".")
OUT = "mv4_eurodental"; FPS = 30; DUR = 9.4
A404 = f"file://{W}/mv_eurodental/B/0000.jpg"
BSEQ = [f"file://{W}/{p}" for p in sorted(glob.glob("mv_eurodental/A/*.jpg"))[-34:]]
CSEQ = [f"file://{W}/{p}" for p in sorted(glob.glob("mv3_eurodental/C/*.jpg"))[:30]]
CALL = f"file://{W}/" + sorted(glob.glob("mv3_eurodental/C/*.jpg"))[40]

HTML = f"""<html><head><meta charset='utf-8'><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:#0B0B0C;overflow:hidden;position:relative;color:#EDEAE4}}
.k{{position:absolute;top:226px;left:80px;font:500 24px {SANS};letter-spacing:.3em;color:#ABA79E}}
.h{{position:absolute;top:268px;left:80px;right:80px;font:500 86px/1.0 {SERIF}}}
.h span{{display:inline-block;margin-right:.22em;will-change:transform}} .h .g{{font-style:italic;color:#C9B68C}}
#ph{{transform-origin:50% 0%;position:absolute;left:295px;top:470px;width:490px;height:1060px;border-radius:48px;box-shadow:0 0 0 13px #000,0 0 0 15px #2a2927,0 40px 90px rgba(0,0,0,.6);overflow:hidden;background:#fff}}
#ph img,.lay{{position:absolute;left:0;top:0;width:490px;height:1060px;object-fit:cover}}
.lab{{position:absolute;top:1572px;left:0;right:0;text-align:center;font:600 36px {SANS}}}
#flash{{position:absolute;inset:0;background:#e5484d;opacity:0}}
#ok{{position:absolute;left:50%;top:50%;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%;background:#2fbf71;color:#fff;font:700 90px/150px Arial;text-align:center;transform:scale(0)}}
#end{{position:absolute;inset:0;padding:0 100px;display:flex;flex-direction:column;justify-content:center;opacity:0}}
#end .t{{font:500 96px/1.04 {SERIF}}} #end .t em{{font-style:italic;color:#C9B68C}} #end div{{will-change:transform}}
.nb{{position:absolute;top:118px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font:500 22px {SANS};letter-spacing:.22em;color:#6B675F;z-index:9}} .nb b{{font:500 34px {SERIF};letter-spacing:.36em;color:#EDEAE4;font-weight:500}}
#end .btn{{margin-top:44px;align-self:flex-start;background:#C9B68C;color:#0B0B0C;font:600 30px {SANS};letter-spacing:.18em;padding:26px 42px;border-radius:999px}} #end .kk{{font:500 24px {SANS};letter-spacing:.3em;color:#ABA79E;margin-bottom:26px}}
#end .s{{font:500 34px/1.45 {SANS};color:#ABA79E;margin-top:56px}} #end .n{{font:500 34px {SERIF};letter-spacing:.36em;color:#C9B68C;margin-top:70px}}
</style></head><body>
<div class='k' id='k'>EURO DENTAL CENTAR · SARAJEVO</div>
<div class='h' id='h1'></div><div class='h' id='h2'></div><div class='h' id='h3'></div>
<div id='ph'><img id='a' src='{A404}'><div id='flash'></div><div class='lay' id='bw' style='overflow:hidden'><img id='b'></div><img id='c'><img id='call' src='{CALL}'><div id='ok'>✓</div></div>
<div class='lab' id='l1' style='color:#E9897A'>eurodentalcentar.ba</div>
<div class='lab' id='l2' style='color:#ABA79E'>„Kontaktirajte nas“ vodi na 404</div>
<div class='lab' id='l3' style='color:#9fc79a'>Naš prijedlog za Euro Dental</div>
<div class='nb'><b>NOSTRIA</b><span>GREŠKA → PRIJEDLOG</span></div><div id='end'><div class='kk'>VAŠA FIRMA?</div><div class='t'><div>Gdje <em>vaša</em> firma</div><div>gubi kupce?</div></div>
<div class='s'>Tapnite danas svoj kontakt na sajtu.<br><span style="color:#EDEAE4">Ili pošaljite link: besplatna analiza za 48 h.</span></div><div class='btn'>LINK U BIU</div></div>
<script>
const B={json.dumps(BSEQ)}, C={json.dumps(CSEQ)};
const heads={{h1:'Gubi pacijente na |jednom dugmetu.',h2:'Tap na broj |telefona.',h3:'Isti tap. |Sada zove.'}};
for(const [id,t] of Object.entries(heads)){{const [a,g]=t.split('|');document.getElementById(id).innerHTML=a.trim().split(' ').map(w=>`<span>${{w}}</span>`).join('')+g.trim().split(' ').map(w=>`<span class=g>${{w}}</span>`).join('')}}
const cl=(x)=>Math.max(0,Math.min(1,x)), ease=(x)=>{{x=cl(x);return 1-Math.pow(1-x,3)}}, io=(x)=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}};
function words(id,tin,tout,t){{const sp=[...document.querySelectorAll('#'+id+' span')];sp.forEach((s,i)=>{{const a=ease((t-tin-i*0.045)/0.28), o=io((t-tout)/0.22);s.style.opacity=a*(1-o);s.style.transform=`translateY(${{(1-a)*44-o*30}}px)`}})}}
function lab(id,tin,tout,t){{const e=document.getElementById(id),a=ease((t-tin)/0.25),o=cl((t-tout)/0.15);e.style.opacity=a*(1-o);e.style.transform=`translateY(${{(1-a)*20}}px)`}}
const T1=1.75,T2=3.85,T3=6.15;
window.render=function(t){{
 words('h1',-1,T1,t); words('h2',T1+0.12,T2,t); words('h3',T2+0.12,T3-0.1,t);
 lab('l1',0.3,T1,t); lab('l2',T1+0.2,T2,t); lab('l3',T2+0.2,T3-0.1,t);
 const ph=document.getElementById('ph');
 // phone punch-in at start, shake on 404, exit at end
 let s=1+0.08*(1-ease(t/0.35)); let sx=0; if(t>0.25&&t<0.65) sx=Math.sin((t-0.25)*70)*10*(1-(t-0.25)/0.4);
 const ex=io((t-T3+0.1)/0.35); s*=1-0.25*ex;
 ph.style.transform=`translateX(${{sx}}px) scale(${{s}})`; ph.style.opacity=1-ex;
 document.getElementById('flash').style.opacity=(t>0.25&&t<0.7)?0.28*Math.sin(Math.PI*(t-0.25)/0.45):0;
 // B: slide up over A, ken-burns zoom to tap area
 const bw=document.getElementById('bw'), b=document.getElementById('b');
 const pb=io((t-T1)/0.32); bw.style.transform=`translateY(${{(1-pb)*1060}}px)`; bw.style.display=t>T1?'block':'none';
 const bi=Math.min(B.length-1,Math.max(0,Math.floor((t-T1-0.32)*30)+0)); b.src=B[bi];
 const z=1+0.45*io((t-T1-0.2)/1.0); b.style.transform=`scale(${{z}})`; b.style.transformOrigin='0% 52%';
 // C: whip in from right
 const c=document.getElementById('c'); const pc=io((t-T2)/0.3); c.style.display=t>T2?'block':'none';
 c.style.transform=`translateX(${{(1-pc)*490}}px)`; bw.style.transform+=` translateX(${{-pc*490}}px)`;
 const ci=Math.min(C.length-1,Math.max(0,Math.floor((t-T2-0.3)*30))); c.src=C[ci];
 const TC=T2+0.3+C.length/30; const call=document.getElementById('call'); const pk=io((t-TC)/0.3);
 call.style.display=t>TC?'block':'none'; call.style.transform=`translateY(${{(1-pk)*1060}}px)`;
 const ok=document.getElementById('ok'); const q=t-TC-0.45; ok.style.transform=`scale(${{q<0?0:q<0.18?q/0.18*1.15:1.15-0.15*cl((q-0.18)/0.12)}})`;
 // end
 const en=document.getElementById('end'); en.style.opacity=cl((t-T3)/0.2);
 [...en.querySelectorAll('.kk,.t>div,.s,.btn')].forEach((d,i)=>{{const a=ease((t-T3-0.05-i*0.12)/0.35);d.style.opacity=a;d.style.transform=`translateY(${{(1-a)*50}}px)`}});
 document.getElementById('k').style.opacity=1-ex;
 return [bi,ci];
}};
</script></body></html>"""

async def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(f"{OUT}/c.html", "w").write(HTML)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = await br.new_page(viewport={"width":1080, "height":1920})
        await pg.goto(f"file://{W}/{OUT}/c.html"); await pg.wait_for_timeout(800)
        await pg.evaluate("document.fonts.ready")
        n = int(DUR*FPS)
        for i in range(n):
            await pg.evaluate(f"render({i/FPS})")
            await pg.evaluate("Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=r;i.onerror=r})))")
            await pg.screenshot(path=f"{OUT}/{i:04d}.jpg", type="jpeg", quality=88)
        await br.close()

def audio():
    T1, T2, T3 = 1.75, 3.85, 6.15
    tapB = T1 + 0.32 + 24/30; tapC = T2 + 0.3 + 20/30; call = T2 + 0.3 + 30/30; ok = call + 0.45
    ms = lambda t: int(t*1000)
    subprocess.run("ffmpeg -y -loglevel error "
      "-f lavfi -i 'sine=f=150:d=0.4,volume=0.55,afade=t=out:st=0.1:d=0.3' "
      "-f lavfi -i 'sine=f=1800:d=0.05,volume=0.45' "
      "-f lavfi -i 'anoisesrc=d=0.3:c=pink:a=0.28,highpass=f=900,afade=t=in:d=0.12,afade=t=out:st=0.15:d=0.15' "
      "-f lavfi -i 'sine=f=660:d=0.7,volume=0.25,afade=t=out:st=0.25:d=0.45' "
      "-f lavfi -i 'sine=f=1320:d=0.5,volume=0.2,afade=t=out:st=0.1:d=0.4' "
      "-f lavfi -i 'sine=f=990:d=0.9,volume=0.2,afade=t=out:st=0.3:d=0.6' "
      f"-filter_complex '[0]adelay=250|250[e];[1]asplit=2[a1][a2];[a1]adelay={ms(tapB)}|{ms(tapB)}[t1];[a2]adelay={ms(tapC)}|{ms(tapC)}[t2];"
      f"[2]asplit=3[w1][w2][w3];[w1]adelay={ms(T1)}|{ms(T1)}[x1];[w2]adelay={ms(T2)}|{ms(T2)}[x2];[w3]adelay={ms(T3)}|{ms(T3)}[x3];"
      f"[3]adelay={ms(call)}|{ms(call)}[c];[4]adelay={ms(ok)}|{ms(ok)}[o];[5]adelay={ms(T3+0.2)}|{ms(T3+0.2)}[d];"
      f"[e][t1][t2][x1][x2][x3][c][o][d]amix=inputs=9:normalize=0,apad=whole_dur={DUR}' -ar 44100 -ac 2 {OUT}/a.wav", shell=True, check=True)

asyncio.run(main()); audio()
subprocess.run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {OUT}/%04d.jpg -i {OUT}/a.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart 'out/Nostria novi reel eurodental v4.mp4'", shell=True, check=True)
print("ok")
