import asyncio, os
from PIL import Image, ImageFilter
from playwright.async_api import async_playwright
from r01.fonts import FONTS, SERIF, SANS, img
def prep(src,crop,blurs,out):
    im=Image.open(src).convert('RGB')
    for b in blurs:
        r=im.crop(b).filter(ImageFilter.GaussianBlur(26)); im.paste(r,b)
    im=im.crop(crop); im.save(out); return out, im.size
S=[]
S.append(("dark","5 SAJTOVA RESTORANA · NA TELEFONU","4 mjesta gdje restoran <em>gubi gosta</em> prije stola.",
   prep('r01/galija_full.jpg',(0,380,780,1260),[(90,70,690,672),(90,70,690,672),(90,70,690,672)],'r01/c_gal.png'),(70,805-380,640,90),"cover"))
S.append(("light","01 · REZERVACIJA","Broj za rezervaciju ne može se <em>dodirnuti.</em>",
   prep('r01/princ_v0.jpg',(0,600,780,1300),[(475,758,705,808),(195,860,312,914)],'r01/c_rez.png'),(56,858-600,676,62),""))
S.append(("dark","02 · MENI","Umjesto menija piše <em>„Select Page“.</em>",
   prep('r01/dveri_v0.jpg',(0,0,780,1000),[(240,105,540,225),(395,8,625,48),(170,6,395,50),(150,1160,670,1210)],'r01/c_dveri.png'),(70,254,640,82),""))
S.append(("light","03 · POZIV","Broj piše, ali poziv na dodir <em>ne radi.</em>",
   prep('r01/kibe_v0.jpg',(0,380,780,1000),[(120,565,660,620),(200,635,580,690),(395,790,520,832)],'r01/c_kibe.png'),(256,785-380,280,52),""))
S.append(("dark","04 · SAJT","Gost traži meni. Sajt piše <em>„uskoro“.</em>",
   prep('r01/galija_full.jpg',(0,700,780,1260),[],'r01/c_gal2.png'),(60,1050-700,660,170),""))
S.append(("light","VAŠ RESTORAN?","Šta gost vidi na <em>vašem</em> sajtu?",None,None,"cta"))
N=len(S)
def html(i,s):
    th,k,h,shot,ring,kind=s; dark=th=="dark"
    bg,fg,gold,mute,rule=("#0B0B0C","#EDEAE4","#C9B68C","#ABA79E","#46443F") if dark else ("#EDEAE4","#0B0B0C","#9C8452","#6B675F","#C9BFA9")
    body=""
    if shot:
        p,(w,hh)=shot; top=470 if kind=="cover" else 430; maxh=1225-top; maxw=900
        sc=min(maxw/w,maxh/hh); W,H=int(w*sc),int(hh*sc); L=(1080-W)//2
        rg=f"<div style='position:absolute;left:{ring[0]*sc-8}px;top:{ring[1]*sc-8}px;width:{ring[2]*sc+16}px;height:{ring[3]*sc+16}px;border:6px solid {gold};border-radius:18px'></div>" if ring else ""
        body=f"<div style='position:absolute;left:{L}px;top:{top}px;width:{W}px;height:{H}px;border-radius:26px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,{.55 if dark else .22})'><img src='{img(p)}' style='width:100%;display:block'>{rg}</div>"
    if kind=="cta":
        body=f"<div style='position:absolute;left:96px;right:96px;top:640px'><div style='width:0;height:3px;background:{gold};width:260px;margin-bottom:50px'></div><p style=\"font:500 40px/1.45 {SANS};color:{mute}\">Pošaljite nam link. Za 48 h dobijete listu sa slikama ekrana i prijedlogom.</p><p style=\"margin-top:70px;font:500 50px {SERIF};color:{gold}\">Besplatna analiza · link u biu</p></div>"
    hs="font:500 96px/1.02" if kind in("cover","cta") else "font:500 60px/1.1"
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:{bg};color:{fg};position:relative;overflow:hidden}}
.top{{position:absolute;top:70px;left:96px;right:96px;display:flex;justify-content:space-between;font:500 22px {SANS};letter-spacing:.28em;color:{mute}}}
.top b{{font:500 30px {SERIF};letter-spacing:.36em;color:{fg}}}
.k{{position:absolute;top:165px;left:96px;right:96px;font:500 22px {SANS};letter-spacing:.26em;color:{gold}}}
h1{{position:absolute;top:215px;left:96px;right:96px;{hs} {SERIF}}} em{{font-style:italic;color:{gold}}}
.foot{{position:absolute;left:96px;right:96px;bottom:46px;display:flex;justify-content:space-between;font:500 20px {SANS};letter-spacing:.24em;color:{mute}}}
</style></head><body><div class='top'><b>NOSTRIA</b><span>{i:02d} / {N:02d}</span></div><div class='k'>{k}</div><h1>{h}</h1>{body}
<div class='foot'><span>{'IMENA SMO ZAMUTILI' if shot else 'SARAJEVO'}</span><span>NOSTRIA.AGENCY</span></div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for i,s in enumerate(S,1):
            open('r01/c.html','w').write(html(i,s)); await pg.goto('file://'+os.path.abspath('r01/c.html')); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'r01/car_{i}.png')
        await b.close()
asyncio.run(main())
