import asyncio, os, subprocess, shutil, sys
from playwright.async_api import async_playwright
from reels import FONTS, FIX

PROXY = os.environ.get("HTTPS_PROXY")
SERIF = "CaronFix,Corm,Georgia,serif"; SANS = "Int,Arial,sans-serif"
SW, SH, SX, SY = 520, 1125, 280, 430  # screen geometry in 1080x1920

RIPPLE = """(([x,y,k])=>{let d=document.getElementById('__rp');if(!d){d=document.createElement('div');d.id='__rp';document.body.appendChild(d)}
const r=20+k*40;d.style.cssText=`position:fixed;left:${x-r}px;top:${y-r}px;width:${2*r}px;height:${2*r}px;border-radius:50%;background:rgba(201,182,140,${0.55-k*0.4});border:3px solid rgba(255,255,255,${1-k*0.6});z-index:2147483647;pointer-events:none`})"""

CALL = """<html><body style='margin:0;height:844px;background:linear-gradient(#2b3a2f,#0f1612);color:#fff;font-family:-apple-system,Arial;text-align:center'>
<div style='padding-top:230px;font-size:17px;opacity:.75'>poziv…</div><div style='font-size:32px;margin-top:10px'>{name}</div><div style='font-size:18px;opacity:.75;margin-top:8px'>{num}</div>
<div style='margin:300px auto 0;width:74px;height:74px;border-radius:50%;background:#e5484d'></div></body></html>"""

def template(kicker, head, label, label_col):
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden}}
.hole{{position:absolute;left:{SX}px;top:{SY}px;width:{SW}px;height:{SH}px;border-radius:52px;box-shadow:0 0 0 3000px #0B0B0C}}
.bez{{position:absolute;left:{SX-14}px;top:{SY-14}px;width:{SW+28}px;height:{SH+28}px;border-radius:64px;border:14px solid #000;box-shadow:0 0 0 2px #2a2927}}
.k{{position:absolute;top:250px;left:90px;right:90px;font:500 26px {SANS};letter-spacing:.3em;color:#ABA79E}}
.h{{position:absolute;top:296px;left:90px;right:90px;font:500 104px/1 {SERIF};color:#EDEAE4}}.h em{{font-style:italic;color:#C9B68C}}
.l{{position:absolute;top:1590px;left:0;right:0;text-align:center;font:600 38px {SANS};color:{label_col}}}
</style></head><body><div class='hole'></div><div class='bez'></div><div class='k'>{kicker}</div><div class='h'>{head}</div><div class='l'>{label}</div></body></html>"""

def endcard():
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}*{{margin:0;padding:0}}body{{width:1080px;height:1920px;background:#0B0B0C;color:#EDEAE4;display:flex;flex-direction:column;justify-content:center;padding:0 110px}}
.n{{font:500 40px {SERIF};letter-spacing:.36em;color:#C9B68C;margin-bottom:60px}}.t{{font:500 104px/1.02 {SERIF}}}.t em{{font-style:italic;color:#C9B68C}}
.s{{font:500 36px/1.4 {SANS};color:#ABA79E;margin-top:50px}}</style></head><body>
<div class='n'>NOSTRIA</div><div class='t'>Provjerite<br>svoj sajt<br><em>besplatno.</em></div><div class='s'>Link u biu.</div></body></html>"""

async def shots(pg, d, n):
    os.makedirs(d, exist_ok=True)
    i = len(os.listdir(d))
    for k in range(n):
        await pg.screenshot(path=f"{d}/{i+k:04d}.jpg", type="jpeg", quality=90)

async def capture(job, out):
    if os.path.exists(out): shutil.rmtree(out)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"], proxy={"server": PROXY})
        ctx = await b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg = await ctx.new_page()
        # A: real site, scroll to target, tap
        await pg.goto(job["url"], wait_until="domcontentloaded", timeout=60000); await pg.wait_for_timeout(3500)
        for t in ["Prihvati","Accept","Slažem se","Prihvatam","OK"]:
            try:
                bt = pg.get_by_role("button", name=t)
                if await bt.count(): await bt.first.click(timeout=1200)
            except Exception: pass
        ty = await pg.evaluate(f"(()=>{{const e=({job['sel']})();const r=e.getBoundingClientRect();return r.top+scrollY-422+r.height/2}})()")
        ty = max(0, ty)
        await shots(pg, f"{out}/A", 12)
        N = 40
        for k in range(1, N+1):
            f = k/N; e = f*f*(3-2*f)
            await pg.evaluate(f"window.scrollTo(0,{ty*e})")
            await shots(pg, f"{out}/A", 1)
        pos = await pg.evaluate(f"(()=>{{const e=({job['sel']})();const r=e.getBoundingClientRect();return [r.left+r.width*{job.get('fx',0.5)},r.top+r.height/2]}})()")
        await shots(pg, f"{out}/A", 10)
        for k in range(12):
            await pg.evaluate(f"({RIPPLE})([{pos[0]},{pos[1]},{k/11}])"); await shots(pg, f"{out}/A", 1)
        # B: result
        if job.get("target"):
            await pg.goto(job["target"], wait_until="domcontentloaded", timeout=60000); await pg.wait_for_timeout(2500)
            if job.get("zoom"): await pg.evaluate(f"document.body.style.zoom='{job['zoom']}'")
        else:
            await pg.evaluate("document.getElementById('__rp')&&document.getElementById('__rp').remove()")
        await shots(pg, f"{out}/B", 60)
        # C: our concept + tap -> call
        fix = "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width'></head><body style='margin:0;background:#fff'>" + FIX[job["key"]].replace("padding:70px","padding:110px") + "</body></html>"
        await pg.set_content(fix); await pg.wait_for_timeout(300)
        await shots(pg, f"{out}/C", 24)
        bpos = await pg.evaluate("(()=>{const e=[...document.querySelectorAll('div')].find(d=>/^(Pozovi|Izaberite|Zakaži prvi|WhatsApp)/.test(d.innerText.trim())&&d.children.length==0);const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        for k in range(12):
            await pg.evaluate(f"({RIPPLE})([{bpos[0]},{bpos[1]},{k/11}])"); await shots(pg, f"{out}/C", 1)
        await pg.set_content(CALL.format(name=job["callname"], num=job["callnum"]))
        await shots(pg, f"{out}/C", 36)
        # templates
        tp = await b.new_page(viewport={"width":1080,"height":1920})
        for sc,(head,label,col) in job["scenes"].items():
            open(f"{out}/t.html","w").write(template(job["kicker"], head, label, col))
            await tp.goto(f"file://{os.path.abspath(out)}/t.html"); await tp.wait_for_timeout(400)
            await tp.screenshot(path=f"{out}/tpl_{sc}.png", omit_background=True)
        open(f"{out}/e.html","w").write(endcard())
        await tp.goto(f"file://{os.path.abspath(out)}/e.html"); await tp.wait_for_timeout(400)
        await tp.screenshot(path=f"{out}/end.png")
        await b.close()

def render(out, name):
    parts = []
    for sc in "ABC":
        seg = f"{out}/seg_{sc}.mp4"
        subprocess.run(f"ffmpeg -y -loglevel error -framerate 30 -i {out}/{sc}/%04d.jpg -i {out}/tpl_{sc}.png "
            f"-filter_complex \"color=c=0x0B0B0C:s=1080x1920:r=30[bg];[0]scale={SW}:{SH}[s];[bg][s]overlay={SX}:{SY}:shortest=1[v];[v][1]overlay=0:0,format=yuv420p\" "
            f"-c:v libx264 -preset veryfast -crf 18 {seg}", shell=True, check=True)
        parts.append(seg)
    subprocess.run(f"ffmpeg -y -loglevel error -loop 1 -framerate 30 -t 1.6 -i {out}/end.png -vf format=yuv420p -c:v libx264 -preset veryfast -crf 18 {out}/seg_D.mp4", shell=True, check=True)
    parts.append(f"{out}/seg_D.mp4")
    open(f"{out}/list.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    subprocess.run(f"ffmpeg -y -loglevel error -f concat -safe 0 -i {out}/list.txt -c copy {out}/v.mp4", shell=True, check=True)
    dur = float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {out}/v.mp4", shell=True))
    a = sum(len(os.listdir(f"{out}/{s}")) for s in "A")/30
    b_ = len(os.listdir(f"{out}/B"))/30
    c_tap = a + b_ + 24/30
    subprocess.run("ffmpeg -y -loglevel error "
        f"-f lavfi -i 'sine=f=1800:d=0.05,volume=0.35' -f lavfi -i 'anoisesrc=d=0.3:c=pink:a=0.22,highpass=f=800,afade=t=in:d=0.12,afade=t=out:st=0.18:d=0.12' "
        f"-f lavfi -i 'sine=f=440:d=0.9,volume=0.18,afade=t=out:st=0.5:d=0.4' "
        f"-filter_complex '[0]asplit=2[t1][t2];[t1]adelay={int((a-0.4)*1000)}|{int((a-0.4)*1000)}[x1];[t2]adelay={int(c_tap*1000)}|{int(c_tap*1000)}[x2];[1]asplit=2[w1][w2];[w1]adelay={int(a*1000)}|{int(a*1000)}[y1];[w2]adelay={int((a+b_)*1000)}|{int((a+b_)*1000)}[y2];[2]adelay={int((c_tap+0.4)*1000)}|{int((c_tap+0.4)*1000)}[z];[x1][x2][y1][y2][z]amix=inputs=5:normalize=0,apad=whole_dur={dur}' "
        f"-ar 44100 -ac 2 {out}/a.wav", shell=True, check=True)
    subprocess.run(f"ffmpeg -y -loglevel error -i {out}/v.mp4 -i {out}/a.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart '{name}'", shell=True, check=True)
    return dur

JOBS = {
 "eurodental": dict(key="eurodental", url="https://eurodentalcentar.ba/", target="https://eurodentalcentar.ba/contacts",
   sel="()=>{const a=[...document.querySelectorAll('a[href*=contacts]')][1];return a.parentElement}",
   callname="Euro Dental Centar", callnum="061 513 456", kicker="EURO DENTAL CENTAR · SARAJEVO",
   scenes={"A":("Tapnete broj.","eurodentalcentar.ba","#ABA79E"),"B":("Dobijete <em>404.</em>","Umjesto poziva: greška.","#E9897A"),"C":("Ovako bi <em>trebalo.</em>","Naš prijedlog","#9fc79a")}),
}

if __name__ == "__main__":
    k = sys.argv[1]
    asyncio.run(capture(JOBS[k], f"mv_{k}"))
    print(render(f"mv_{k}", f"out/Nostria novi reel {k}.mp4"))
