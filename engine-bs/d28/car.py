import asyncio, os, sys
sys.path.insert(0,'.')
from PIL import Image
from playwright.async_api import async_playwright
from h25.fonts import FONTS, SERIF, SANS, img
def prep(src,crop,out):
    im=Image.open(src).convert('RGB').crop(crop); im.save(out); return out, im.size, crop[1]
S=[]
# theme, kicker, heading, shot, rings(orig coords), kind
S.append(("light","IZA SCENE · KAKO PROVJERAVAMO SAJT","Ovo provjerimo na <em>svakom</em> sajtu.",prep('d28/tc_top.jpg',(0,0,780,1060),'d28/c1.png'),[],"cover"))
S.append(("dark","01 · PRVI EKRAN","Šta nudite i <em>koliko košta</em>, bez skrolanja.",prep('d28/tc_top.jpg',(0,380,780,1620),'d28/c2.png'),[(515,1450,190,90)],""))
S.append(("light","02 · CIJENA","Cijena piše na <em>svakoj</em> ponudi.",prep('d28/off2.jpg',(0,1040,780,1528),'d28/c3.png'),[(75,1405,330,110)],""))
S.append(("dark","03 · UPIT","Do upita <em>jednim</em> dodirom.",prep('d28/detail.jpg',(0,160,780,1320),'d28/c4.png'),[(30,1150,330,100)],""))
S.append(("light","04 · KONTAKT","Svaki kontakt se može <em>dodirnuti.</em>",prep('d28/kontakt.jpg',(0,150,780,940),'d28/c5.png'),[(28,330,724,590)],""))
S.append(("dark","VAŠA FIRMA?","Šta kupac vidi na <em>vašem</em> sajtu?",None,[],"cta"))
N=len(S)
def html(i,s):
    th,k,h,shot,rings,kind=s; dark=th=="dark"
    bg,fg,gold,mute=("#0B0B0C","#EDEAE4","#C9B68C","#ABA79E") if dark else ("#EDEAE4","#0B0B0C","#9C8452","#6B675F")
    body=""
    if shot:
        p,(w,hh),oy=shot; top=490 if kind=="cover" else 400; maxh=1240-top; maxw=900
        sc=min(maxw/w,maxh/hh); W,H=int(w*sc),int(hh*sc); L=(1080-W)//2
        rg="".join(f"<div style='position:absolute;left:{x*sc-8}px;top:{(y-oy)*sc-8}px;width:{ww*sc+16}px;height:{rh*sc+16}px;border:6px solid {'#C9B68C' if dark else '#9C8452'};border-radius:18px'></div>" for x,y,ww,rh in rings)
        body=f"<div style='position:absolute;left:{L}px;top:{top}px;width:{W}px;height:{H}px;border-radius:26px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,{.55 if dark else .22})'><img src='{img(p)}' style='width:100%;display:block'>{rg}</div>"
    if kind=="cover":
        body+=f"<p style=\"position:absolute;top:418px;left:96px;font:500 30px {SANS};color:{mute}\">Primjer: sajt našeg klijenta, Travel Centar.</p>"
    if kind=="cta":
        body=f"<div style='position:absolute;left:96px;right:96px;top:560px'><div style='height:3px;background:{gold};width:260px;margin-bottom:50px'></div><p style=\"font:500 40px/1.45 {SANS};color:{mute}\">Pošaljite nam link. Prođemo vaš sajt ili profil kao kupac i pokažemo gdje zapne.</p><p style=\"margin-top:70px;font:500 52px {SERIF};color:{gold}\">Besplatna analiza · link u biu</p></div>"
    hs="font:500 92px/1.02" if kind in("cover","cta") else "font:500 64px/1.08"
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:{bg};color:{fg};position:relative;overflow:hidden}}
.top{{position:absolute;top:70px;left:96px;right:96px;display:flex;justify-content:space-between;font:500 22px {SANS};letter-spacing:.28em;color:{mute}}}
.top b{{font:500 30px {SERIF};letter-spacing:.36em;color:{fg}}}
.k{{position:absolute;top:160px;left:96px;right:96px;font:500 22px {SANS};letter-spacing:.26em;color:{gold}}}
h1{{position:absolute;top:208px;left:96px;right:96px;{hs} {SERIF}}} em{{font-style:italic;color:{gold}}}
.foot{{position:absolute;left:96px;right:96px;bottom:40px;display:flex;justify-content:space-between;font:500 20px {SANS};letter-spacing:.24em;color:{mute}}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>{i:02d} / {N:02d}</span></div><div class='k'>{k}</div><h1>{h}</h1>{body}
<div class='foot'><span>{'TRAVELCENTAR.BA · 28. 12. 2026.' if shot else 'SARAJEVO'}</span><span>NOSTRIA.AGENCY</span></div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for i,s in enumerate(S,1):
            open('d28/c.html','w').write(html(i,s)); await pg.goto('file://'+os.path.abspath('d28/c.html')); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'd28/car_{i}.png')
        await b.close()
    ims=[Image.open(f'd28/car_{i}.png').resize((540,675)) for i in range(1,N+1)]
    sh=Image.new('RGB',(540*3+20,675*2+10),'gray')
    for j,im in enumerate(ims): sh.paste(im,((j%3)*550,(j//3)*685))
    sh.save('d28/car_sheet.jpg',quality=88)
asyncio.run(main())
