import asyncio,os
from playwright.async_api import async_playwright
from reels import FONTS, img
SERIF="'CaronFix','Corm',Georgia,serif"; SANS="'Int',Arial,sans-serif"
G=img('tc/graph.jpg'); SF='file://'+os.path.abspath('sf')
S=540/390
html=f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;font-family:{SANS};overflow:hidden;position:relative}}
.top{{position:absolute;top:200px;left:96px;right:96px;display:flex;justify-content:space-between;font:500 23px {SANS};letter-spacing:.22em;color:#6B675F;z-index:5}}
.top b{{font:500 36px {SERIF};letter-spacing:.36em;color:#EDEAE4;font-weight:500}}
.cap{{position:absolute;left:96px;right:96px;top:300px;opacity:0;z-index:5}}
.k{{font:500 24px {SANS};letter-spacing:.3em;color:#ABA79E}}
h1{{font:500 96px/1.0 {SERIF};margin-top:20px}} em{{font-style:italic;color:#C9B68C}}
#ph{{position:absolute;left:{(1080-540-28)//2}px;top:700px;width:{540+28}px;border:14px solid #1d1d1f;border-radius:78px;overflow:hidden;background:#000;box-shadow:0 50px 120px rgba(0,0,0,.6)}}
#scr{{width:540px;height:{int(844*S)}px;display:block;object-fit:cover}}
.ov{{position:absolute;left:14px;top:14px;width:540px;height:{int(844*S)}px;pointer-events:none}}
#ring{{position:absolute;border:5px solid #C9B68C;border-radius:18px;opacity:0;box-shadow:0 0 0 9999px rgba(0,0,0,0)}}
#rip{{position:absolute;border-radius:50%;background:rgba(255,255,255,.45);border:6px solid #fff;opacity:0}}
.sc{{position:absolute;left:96px;right:96px;top:330px;bottom:520px;display:flex;flex-direction:column;justify-content:center;opacity:0}}
.big{{font:500 300px/1 {SERIF};color:#C9B68C;font-variant-numeric:lining-nums;font-feature-settings:"lnum"}}
.lab{{font:500 52px/1.2 {SANS};margin-top:24px}} .sub{{font:500 30px {SANS};color:#ABA79E;margin-top:16px}}
.card{{margin-top:50px;border-radius:30px;overflow:hidden;border:2px solid #26252a}} .card img{{width:100%;display:block}}
.ct{{margin-top:60px;font:500 46px/1.35 {SANS}}} .btn{{margin-top:40px;align-self:flex-start;background:#C9B68C;color:#0B0B0C;font:600 30px {SANS};letter-spacing:.18em;padding:28px 44px;border-radius:999px}}
.chips{{display:flex;gap:18px;margin-top:28px}} .chip{{border:2px solid #46443F;border-radius:999px;padding:12px 26px;font:500 28px {SANS}}} .chip b{{color:#C9B68C;font-weight:600}}
</style></head><body>
<div class='top'><b>NOSTRIA</b><span>REZULTAT</span></div>
<div class='cap' id='c0'><div class='k'>TRAVEL CENTAR SARAJEVO</div><h1>4,5× više <em>ljudi</em><br>za mjesec dana.</h1><div class='chips'><div class='chip'><b>+349%</b> ljudi</div><div class='chip'><b>+259%</b> novih pregleda</div></div></div>
<div class='cap' id='c1'><div class='k'>NOVI SAJT · TRAVELCENTAR.BA</div><h1>Prvo što vidiš:<br><em>ponuda.</em></h1></div>
<div class='cap' id='c2'><div class='k'>NOVI SAJT · TRAVELCENTAR.BA</div><h1><em>Cijena</em> na<br>svakoj ponudi.</h1></div>
<div class='cap' id='c3'><div class='k'>NOVI SAJT · TRAVELCENTAR.BA</div><h1>WhatsApp<br><em>jednim</em> dodirom.</h1></div>
<div id='ph'><img id='scr' src='{SF}/0000.jpg'><div class='ov'><div id='ring' style='left:{int(32*S)}px;top:{int(343*S)}px;width:{int(170*S)}px;height:{int(80*S)}px'></div><div id='rip' style='left:{int(342*S)}px;top:{int(796*S)}px'></div></div></div>
<div class='sc' id='s1'><div class='k'>RAZLIČITI LJUDI KOJI SU VIDJELI PROFIL</div><div class='big' id='n1'>+0%</div><div class='lab'>803 osobe za 35 dana.</div><div class='sub' style='font-size:34px;margin-top:30px'>Ljudi koji ih nisu pratili: <b style="color:#C9B68C">+259%</b> pregleda.</div></div>
<div class='sc' id='s2'><div class='k'>PRAVI EKRAN IZ APLIKACIJE</div><h1 style='font-size:88px'>Pravi graf,<br><em>bez</em> uljepšavanja.</h1><div class='card'><img id='gimg' src='{G}' style='clip-path:inset(0 100% 0 0)'></div><div class='sub'>Instagram @travelcentarsa · 16. 11. – 20. 12. 2026.</div></div>
<div class='sc' id='s3'><div class='k'>VAŠA FIRMA?</div><h1>Gdje <em>vaša</em> firma<br>gubi kupce?</h1><div class='ct'>Besplatna analiza za 48 h.</div><div class='btn'>LINK U BIU</div></div>
<script>
const ease=x=>{{x=Math.min(Math.max(x,0),1);return 1-Math.pow(1-x,3)}};
const win=(t,a,b,fi=.25,fo=.2)=>t<a||t>=b?0:Math.min(1,(t-a)/fi,(b-t)/fo);
const CAP=[[0,1.6],[1.6,4.2],[4.2,6.3],[6.3,7.7]];
async function render(t){{
 CAP.forEach(([a,b],i)=>{{const e=document.getElementById('c'+i);let o=win(t,a,b);if(i==0&&t<.3)o=1;e.style.opacity=o;e.style.transform='translateY('+((1-ease((t-a)/.35))*30*(i==0?0:1))+'px)'}});
 const fi=Math.min(227,Math.max(0,Math.round(t*30)));const im=document.getElementById('scr');const src='{SF}/'+String(fi).padStart(4,'0')+'.jpg';
 if(!im.src.endsWith(src.split('/').pop())){{im.src=src;await im.decode().catch(()=>{{}})}}
 const ph=document.getElementById('ph');let py=0,po=1;if(t>7.6){{const p=ease((t-7.6)/.5);py=p*900;po=1-p}}ph.style.transform='translateY('+py+'px)';ph.style.opacity=po;
 const r=document.getElementById('ring');r.style.opacity=t>4.35&&t<6.25?Math.min(1,(t-4.35)/.2):0;r.style.transform='scale('+(1+0.15*(1-ease((t-4.35)/.4)))+')';
 const rp=document.getElementById('rip');if(t>6.7&&t<7.4){{const p=(t-6.7)/.7;const d=40+220*p;rp.style.width=rp.style.height=d+'px';rp.style.marginLeft=rp.style.marginTop=(-d/2)+'px';rp.style.opacity=1-p*0.9}}else rp.style.opacity=0;
 [['s1',7.9,10.0],['s2',10.0,12.1],['s3',12.1,14.5]].forEach(([id,a,b])=>{{const e=document.getElementById(id);e.style.opacity=id=='s3'?Math.min(1,Math.max(0,(t-a)/.25)):win(t,a,b);e.style.transform='translateY('+((1-ease((t-a)/.35))*40)+'px)'}});
 const p=ease((t-8.05)/1.1);document.getElementById('n1').textContent='+'+Math.round(349*Math.max(0,p))+'%';
 const gp=ease((t-10.25)/1.4);document.getElementById('gimg').style.clipPath='inset(0 '+(100-100*Math.max(0,gp))+'% 0 0)';
}}
</script></body></html>"""
async def main():
    os.makedirs('tc2f',exist_ok=True)
    for f in os.listdir('tc2f'): os.remove('tc2f/'+f)
    open('tcreel2.html','w').write(html)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto('file://'+os.path.abspath('tcreel2.html')); await pg.wait_for_timeout(800)
        N=int(14.5*30)
        for i in range(N):
            await pg.evaluate(f'render({i/30})')
            await pg.screenshot(path=f'tc2f/{i:04d}.jpg',type='jpeg',quality=90)
        await b.close()
asyncio.run(main())
