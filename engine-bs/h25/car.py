import asyncio, os
from PIL import Image, ImageFilter
from playwright.async_api import async_playwright
from h25.fonts import FONTS, SERIF, SANS, img
def prep(src,crop,blurs,out):
    im=Image.open(src).convert('RGB')
    for b in blurs:
        r=im.crop(b).filter(ImageFilter.GaussianBlur(12)); im.paste(r,b)
    im=im.crop(crop); im.save(out); return out, im.size
S=[]
# (theme, kicker, sentence html, img, ring(x,y,w,h in crop px) or None)
S.append(("dark","PROVJERILI SMO 8 HOTELSKIH SAJTOVA · NA TELEFONU","5 mjesta gdje hotel <em>gubi gosta</em> prije rezervacije.",
   prep('h25/v_bristol_9.jpg',(0,0,780,1000),[(40,10,380,135),(190,290,430,350),(190,600,240,760),(0,775,345,810)],'h25/c_bristol.png'),(12,530,756,140),"cover"))
S.append(("light","01 · TELEFON","Sajt iz 2012: na telefonu je <em>sve sitno.</em>",('h25/konak_blur.png',(780,700)),None,""))
S.append(("dark","02 · POZIV","Broj se ne može <em>dodirnuti</em>, a mail piše „(at)“.",
   prep('h25/president_tel.jpg',(0,540,780,1250),[(270,880,510,926),(0,1500,780,1688)],'h25/c_pres.png'),(56,836-540,668,96),""))
S.append(("light","03 · PRVI EKRAN","Prvo što gost vidi je <em>formular</em>, ne soba.",
   prep('h25/v_kovaci_9.jpg',(0,0,780,1100),[(190,25,560,175),(0,232,330,312)],'h25/c_kov.png'),(20,735,740,365),""))
S.append(("dark","04 · NASLOV","Naslov <em>odsječen</em>, tekst preko slike.",
   prep('h25/v_bristol_9.jpg',(0,380,780,940),[(190,600,240,760),(0,775,345,810)],'h25/c_bristol2.png'),(12,150,756,140),""))
S.append(("light","05 · PRAZNO","Pola prvog ekrana je <em>prazno.</em>",
   prep('h25/v_saraj_9.jpg',(0,0,780,1300),[(290,0,500,300)],'h25/c_saraj.png'),(20,310,740,640),""))
S.append(("dark","VAŠ HOTEL?","Šta gost vidi na <em>vašem</em> sajtu?",None,None,"cta"))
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
            open('h25/c.html','w').write(html(i,s)); await pg.goto('file://'+os.path.abspath('h25/c.html')); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'h25/car_{i}.png')
        await b.close()
asyncio.run(main())
