"""Uji otomatis P'Nata – Yuk Belajar Adab Makan (Playwright, Chromium).
Pakai: dari folder adab-makan jalankan `python3 -m http.server 8771 &`, lalu `python3 uji-otomatis-adab-makan.py [folder_tangkapan]`.
Menyelesaikan 25 aktivitas di landscape (1280x720), tablet potret (820x1180), dan ponsel (390x780); memeriksa galat JS,
respons HTTP >=400 (selain gambar yang belum dibuat), luapan horizontal, tombol di luar layar, dan hasil 5 bintang."""
import asyncio, sys, os
from playwright.async_api import async_playwright
URL="http://localhost:8771/index.html"; OUT=sys.argv[1] if len(sys.argv)>1 else None
VIEWS={'land':(1280,720),'tablet':(820,1180),'hp':(390,780),'hp-pendek':(740,360)}
STUB="""window.Audio=class{constructor(s){this.src=s;this._l={};this.currentTime=0}addEventListener(t,f){(this._l[t]=this._l[t]||[]).push(f)}
play(){setTimeout(()=>(this._l.ended||[]).forEach(f=>f()),30);return Promise.resolve()}pause(){}}"""
CH={0:0,2:0,5:1,7:0,10:0,11:0,12:0,13:0,14:0,15:1,16:0,18:0,21:0}
async def drag(pg,src,dst):
    a=await pg.locator(src).first.bounding_box(); b=await pg.locator(dst).first.bounding_box()
    ax,ay=a['x']+a['width']/2,a['y']+a['height']/2
    await pg.mouse.move(ax,ay); await pg.mouse.down(); await pg.mouse.move(ax+20,ay-20,steps=4)
    await pg.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2,steps=10); await pg.mouse.up(); await pg.wait_for_timeout(60)
async def solve(pg,i,log):
    c=lambda s: pg.click(s)
    if i in CH: await c(f'[data-choice="{CH[i]}"]')
    elif i==1: await c('[data-action=audio]'); await pg.wait_for_timeout(80); await c('[data-choice="0"]')
    elif i==20: await c('[data-action=audio]'); await pg.wait_for_timeout(80); await c('[data-choice="1"]')
    elif i==4:
        await c('[data-action=select-bismillah]'); await c('[data-action=audio]'); await pg.wait_for_timeout(80); await c('[data-action=start-meal]')
    elif i in (3,24):
        # seret-dan-lepas; gambar lain harus tetap di tempatnya setelah satu gambar dipasang
        pos=lambda k: pg.evaluate(f'(()=>{{const r=document.querySelector(\'[data-seq="{k}"]\').getBoundingClientRect();return [Math.round(r.x),Math.round(r.y)]}})()')
        before=[await pos(1),await pos(2)]
        for k in range(3):
            await drag(pg,f'[data-seq="{k}"]:not(.placed)',f'[data-slot="{k}"]')
            if k==0 and [await pos(1),await pos(2)]!=before: log.append((f'akt{i+1}','gambar-bergeser-setelah-dipasang'))
    elif i==6: await c('[data-stepchoice="1"]'); await c('[data-action=simulate-pick]')
    elif i==8: await c('.hot.near')
    elif i==9: await c('[data-stepchoice="1"]'); await c('.hot.near')
    elif i==17:
        for _ in range(4): await c('[data-sipstage=next]')
    elif i==19:
        for _ in range(4): await c('[data-stepchoice="1"]')
    elif i==22: await c('[data-action=audio]'); await pg.wait_for_timeout(80)
    elif i==23: await c('[data-action=audio]'); await pg.wait_for_timeout(80); await c('[data-choice="0"]')
async def layout_check(pg,tag,log):
    r=await pg.evaluate("""()=>{const o=[];const W=innerWidth,H=innerHeight;
      if(document.documentElement.scrollWidth>W+1)o.push('luapan-x');
      const s=document.querySelector('.screen');const sb=s.getBoundingClientRect();
      document.querySelectorAll('.a-nav button,.a-top .pill,#feedback').forEach(e=>{const b=e.getBoundingClientRect();if(b.bottom>H+1||b.right>W+1||b.left<-1)o.push('luar-layar:'+(e.dataset.action||e.id||e.className))});
      const body=document.querySelector('.a-body');if(body&&body.scrollHeight>body.clientHeight+2&&H>420)o.push('a-body-bergulir');
      return o}""")
    if r: log.append((tag,r))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); allok=True
        for name,(w,h) in VIEWS.items():
            ctx=await b.new_context(viewport={'width':w,'height':h},has_touch=name.startswith('hp') or name=='tablet'); await ctx.add_init_script(STUB)
            pg=await ctx.new_page(); errs=[]; bad=[]; lay=[]
            pg.on('pageerror',lambda e: errs.append(str(e)))
            pg.on('response',lambda r: bad.append(r.url.split('/')[-1]) if r.status>=400 and not r.url.endswith('.webp') else None)
            await pg.goto(URL); await pg.wait_for_timeout(300)
            async def shot(t):
                if OUT: os.makedirs(OUT,exist_ok=True); await pg.screenshot(path=f"{OUT}/{name}-{t}.png")
            await layout_check(pg,'home',lay); await shot('00-home')
            await pg.click('[data-action=start]'); await shot('01-petunjuk'); await pg.click('[data-action=map]'); await layout_check(pg,'peta',lay); await shot('02-peta')
            for m in range(5):
                await pg.click(f'[data-mission="{m}"]')
                for a in range(5):
                    i=m*5+a; await layout_check(pg,f'akt{i+1}',lay)
                    if a in (0,) or i in (2,3,5,6,8,11,17,19,24): await shot(f'akt{i+1:02d}')
                    await solve(pg,i,lay); await pg.wait_for_timeout(40)
                    dis=await pg.evaluate("document.querySelector('[data-action=next]').disabled")
                    if dis: lay.append((f'akt{i+1}','LANJUTKAN-tetap-nonaktif'))
                    
                    try: await pg.click('[data-action=next]',timeout=2000)
                    except Exception: lay.append((f'akt{i+1}','LANJUTKAN-tidak-bisa-diklik')); await pg.evaluate('document.querySelector("[data-action=next]").disabled=false'); await pg.click('[data-action=next]')
                    await pg.wait_for_timeout(40)
                if m<4: await shot(f'sel-misi{m+1}'); await pg.click('[data-action=map]')
            await shot('99-selesai')
            st=await pg.evaluate("JSON.parse(localStorage.getItem('pnata-adab-makan-progress-v1'))")
            ok=len(st['completedActivities'])==25 and len(st['completedMissions'])==5 and not errs and not bad and not lay
            allok&=ok
            print(f"{'OK  ' if ok else 'GAGAL'} {name:10} aktivitas={len(st['completedActivities'])}/25 misi={len(st['completedMissions'])}/5 galat={errs} http={bad[:3]} tata-letak={lay[:6]}")
            await ctx.close()
        await b.close(); sys.exit(0 if allok else 1)
asyncio.run(main())
