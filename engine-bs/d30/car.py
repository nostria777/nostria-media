import asyncio, os, sys
sys.path.insert(0,'.')
from PIL import Image
from playwright.async_api import async_playwright
from h25.fonts import FONTS, SERIF, SANS, img
def prep(src,crop,out):
    im=Image.open(src).convert('RGB').crop(crop); im.save(out); return out, im.size, crop[1], crop[0]
g=Image.open('d30/graph.png'); gw,gh=g.size
# December zoom of the real graph (x from Dec 2 onward incl. y axis labels cut)
gz=g.crop((400,0,gw,gh)); gz.save('d30/graph_dec.png')
S=[]
S.append(("light","REZULTAT · TRAVEL CENTAR SARAJEVO","+348,6% ljudi.<br><em>Za 35 dana.</em>",("d30/graph.png",(gw,gh),0,0),[],"cover"))
S.append(("dark","ŠTA SMO PROMIJENILI · 01","Upit na WhatsApp <em>jednim dodirom.</em>",prep('d30/tc_full.jpg',(0,380,780,1240),'d30/c2.png'),[(32,1080,514,104)],""))
S.append(("light","ŠTA SMO PROMIJENILI · 02","Cijena piše na <em>svakoj</em> ponudi.",prep('d30/tc_full.jpg',(0,3560,780,4640),'d30/c3.png'),[(46,4440,362,165)],""))
S.append(("dark","INSTAGRAM · 16. 11. – 20. 12. 2026.","Došli su i <em>novi</em> ljudi.",("d30/graph.png",(gw,gh),0,0),[(470,10,311,316)],"stats"))
S.append(("light","VAŠA FIRMA?","Gdje vaša firma <em>gubi</em> kupce?",None,[],"cta"))
N=len(S)
def html(i,s):
    th,k,h,shot,rings,kind=s; dark=th=="dark"
    bg,fg,gold,mute=("#0B0B0C","#EDEAE4","#C9B68C","#ABA79E") if dark else ("#EDEAE4","#0B0B0C","#9C8452","#6B675F")
    body=""
    if shot:
        p,(w,hh),oy,ox=shot
        top={"cover":500,"stats":360}.get(kind,370); maxh={"cover":700,"stats":440}.get(kind,1250-top); maxw=888
        sc=min(maxw/w,maxh/hh); W,H=int(w*sc),int(hh*sc); L=96 if kind in("cover","stats") else (1080-W)//2
        rg="".join(f"<div style='position:absolute;left:{(x-ox)*sc-8}px;top:{(y-oy)*sc-8}px;width:{ww*sc+16}px;height:{rh*sc+16}px;border:6px solid {'#C9B68C' if dark else '#9C8452'};border-radius:18px'></div>" for x,y,ww,rh in rings)
        pad="padding:18px 0;background:#0d1016;" if kind in("cover","stats") else ""
        body=f"<div style='position:absolute;left:{L}px;top:{top}px;width:{W}px;border-radius:26px;overflow:hidden;{pad}box-shadow:0 30px 70px rgba(0,0,0,{.55 if dark else .25})'><div style='position:relative'><img src='{img(p)}' style='width:100%;display:block'>{rg}</div></div>"
        if kind=="cover":
            body+=f"<p style=\"position:absolute;top:{top+H+36+40}px;left:96px;right:96px;font:500 30px/1.4 {SANS};color:{mute}\">Pravi graf iz aplikacije klijenta. Šta smo promijenili, na sljedećim slajdovima.</p>"
        if kind=="stats":
            rows=[("803","ljudi je vidjelo profil","+348,6%"),("7.264","pregleda","+60,9%"),("Pregledi","od nepratilaca","+258,5%")]
            r="".join(f"<div style='display:flex;justify-content:space-between;align-items:baseline;border-top:2px solid #2a2930;padding:16px 0'><span style=\"font:500 34px {SANS}\">{a} <span style='color:{mute}'>{b}</span></span><span style=\"font:500 52px {SERIF};color:{gold}\">{c}</span></div>" for a,b,c in rows)
            body+=f"<div style='position:absolute;left:96px;right:96px;top:{top+H+36+30}px'>{r}</div>"
    if kind=="cta":
        body=f"<div style='position:absolute;left:96px;right:96px;top:600px'><div style='height:3px;background:{gold};width:260px;margin-bottom:50px'></div><p style=\"font:500 40px/1.45 {SANS};color:{mute}\">Pošaljite nam link. Prođemo vaš sajt ili profil kao kupac i pokažemo gdje zapne.</p><p style=\"margin-top:70px;font:500 52px {SERIF};color:{gold}\">Besplatna analiza · link u biu</p></div>"
    hs="font:500 104px/1.0" if kind in("cover","cta") else "font:500 64px/1.08"
    foot={"cover":"@TRAVELCENTARSA · UZ DOZVOLU","stats":"@TRAVELCENTARSA · UZ DOZVOLU","cta":"SARAJEVO"}.get(kind,"TRAVELCENTAR.BA · 30. 12. 2026.")
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:{bg};color:{fg};position:relative;overflow:hidden}}
.top{{position:absolute;top:70px;left:96px;right:96px;display:flex;justify-content:space-between;font:500 22px {SANS};letter-spacing:.28em;color:{mute}}}
.top b{{font:500 30px {SERIF};letter-spacing:.36em;color:{fg}}}
.k{{position:absolute;top:160px;left:96px;right:96px;font:500 22px {SANS};letter-spacing:.26em;color:{gold}}}
h1{{position:absolute;top:208px;left:96px;right:96px;{hs} {SERIF}}} em{{font-style:italic;color:{gold}}}
.foot{{position:absolute;left:96px;right:96px;bottom:40px;display:flex;justify-content:space-between;font:500 20px {SANS};letter-spacing:.24em;color:{mute}}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>{i:02d} / {N:02d}</span></div><div class='k'>{k}</div><h1>{h}</h1>{body}
<div class='foot'><span>{foot}</span><span>NOSTRIA.AGENCY</span></div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for i,s in enumerate(S,1):
            open('d30/c.html','w').write(html(i,s)); await pg.goto('file://'+os.path.abspath('d30/c.html')); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'd30/car_{i}.png')
            ov=await pg.evaluate("Math.max(...[...document.querySelectorAll('body *')].map(e=>e.getBoundingClientRect().bottom))")
            print(i,'maxbottom',ov)
        await b.close()
    ims=[Image.open(f'd30/car_{i}.png').resize((540,675)) for i in range(1,N+1)]
    sh=Image.new('RGB',(540*3+20,675*2+10),'gray')
    for j,im in enumerate(ims): sh.paste(im,((j%3)*550,(j//3)*685))
    sh.save('d30/car_sheet.jpg',quality=88)
asyncio.run(main())
