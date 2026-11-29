import base64, asyncio, sys, os
OUT=sys.argv[1] if len(sys.argv)>1 else 'out'; os.makedirs(OUT, exist_ok=True)
from playwright.async_api import async_playwright
def b64(p): return "data:image/png;base64,"+base64.b64encode(open(p,'rb').read()).decode()
LW, LG = b64('tools/logo-white.png'), b64('tools/logo-grad.png')
HEAD='<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet"><style>body{margin:0}*{box-sizing:border-box}</style>'
GRAD="linear-gradient(120deg,#1B1182 0%,#4F30E5 50%,#2CD3D9 100%)"
BAR="linear-gradient(135deg,#3B1FC0 0%,#5A36E8 40%,#456DE6 75%,#39A3E1 100%)"
INK="#1B1640"; ACC="#5A36E8"; MUTED="#5B5F7A"
J="'Plus Jakarta Sans',sans-serif"
def brand(dark=False, left=96, top=96):
    return f'<div style="position:absolute;left:{left}px;top:{top}px;display:flex;align-items:center;gap:15px"><img src="{LW if dark else LG}" style="height:56px"><span style="font-family:{J};font-weight:800;font-size:40px;letter-spacing:-.02em;color:{"#fff" if dark else INK}">Tripleaf</span></div>'
def ring(l,t,s,o): return f'<div style="position:absolute;left:{l}px;top:{t}px;width:{s}px;height:{s}px;border-radius:50%;border:2px solid rgba(255,255,255,{o})"></div>'
def pagenum(n,tot,dark=False): return f'<div style="position:absolute;right:96px;top:110px;font:600 24px Inter;color:{"rgba(255,255,255,.7)" if dark else MUTED}">{n}/{tot}</div>'
def kicker(t,c=ACC): return f'<div style="font:600 22px Inter;letter-spacing:.08em;text-transform:uppercase;color:{c}">{t}</div>'
pages={}
W,H=1080,1350
# --- Carousel ---
pages['ig1-carousel-1.png']=(W,H,f'''<div style="width:{W}px;height:{H}px;position:relative;overflow:hidden;background:{GRAD};font-family:Inter">{ring(560,700,800,.16)}{ring(700,840,520,.12)}{brand(True)}{pagenum(1,5,True)}
<div style="position:absolute;left:96px;top:360px;width:888px;display:flex;flex-direction:column;gap:32px">{kicker("Save this for after your next trip","rgba(255,255,255,.8)")}
<div style="font-family:{J};font-weight:800;font-size:112px;line-height:1.02;letter-spacing:-.03em;color:#fff">What to do with 1,000+ trip photos</div>
<div style="font-size:36px;color:rgba(255,255,255,.85)">(that isn't "nothing")</div></div>
<div style="position:absolute;left:96px;bottom:96px;font:600 28px Inter;color:#fff">Swipe →</div></div>''')
tips=[("Do it within two weeks","The longer the photos sit, the less likely you are to ever sort them. Pick a date while the trip still feels close."),
("Don't sort by hand","Dragging photos into folders is where most people give up. Use something that keeps the best shots and groups them by place and day for you."),
("Keep the small moments","Mix the big views with the meal, the train ride and the view from the hotel window. Those are the photos you'll want later."),
("Put it where you'll see it","A printed book on the shelf gets opened. A folder called \"Italy 2026\" doesn't.")]
for i,(h,b) in enumerate(tips):
    extra = f'<div style="position:absolute;left:96px;bottom:96px;width:888px;background:#fff;border-radius:20px;padding:36px 40px;box-shadow:0 2px 10px rgba(27,22,64,.06)"><div style="font-family:{J};font-weight:800;font-size:36px;color:{INK}">TripLeaf does steps 2 to 4 for you.</div><div style="font:600 28px Inter;color:{ACC};margin-top:10px">Upload the camera roll → tripleaf.app</div></div>' if i==3 else ''
    pages[f'ig1-carousel-{i+2}.png']=(W,H,f'''<div style="width:{W}px;height:{H}px;position:relative;overflow:hidden;background:#F8F8FC;font-family:Inter;color:{INK}">{brand()}{pagenum(i+2,5)}
<div style="position:absolute;left:96px;top:200px;bottom:300px;width:888px;display:flex;flex-direction:column;justify-content:center;gap:40px">
<div style="width:120px;height:120px;border-radius:24px;background:{BAR};display:flex;align-items:center;justify-content:center;font-family:{J};font-weight:800;font-size:64px;color:#fff">{i+1}</div>
<div style="font-family:{J};font-weight:800;font-size:96px;line-height:1.04;letter-spacing:-.02em">{h}</div>
<div style="font-size:42px;line-height:1.5;color:{MUTED}">{b}</div></div>{extra}</div>''')
# --- IG2 POV ---
pages['ig2-pov.png']=(W,H,f'''<div style="width:{W}px;height:{H}px;position:relative;overflow:hidden;background:{GRAD};font-family:Inter">{ring(-200,820,760,.14)}{ring(620,-220,700,.14)}{brand(True)}
<div style="position:absolute;left:96px;top:380px;width:888px;display:flex;flex-direction:column;gap:40px">
<div style="font-family:{J};font-weight:800;font-size:104px;line-height:1.04;letter-spacing:-.03em;color:#fff">POV: you said you'd make a photo book from your last trip.</div>
<div style="font-family:{J};font-weight:700;font-size:52px;color:rgba(255,255,255,.85)">That was two years ago.</div></div>
<div style="position:absolute;left:96px;bottom:96px;background:#fff;color:{ACC};font:600 30px Inter;padding:20px 36px;border-radius:999px">tripleaf.app</div></div>''')
# --- IG3 chapters ---
def chapter_list(scale=1.0):
    rows=[("Day 1–2","Paris",""),("Day 3–4","Nice",""),("Day 5–7","Cinque Terre",""),("Day 8–10","Rome","")]
    out=''
    for d,p,n in rows:
        out+=f'<div style="display:flex;align-items:center;gap:28px;background:#fff;border-radius:18px;padding:30px 36px;box-shadow:0 2px 10px rgba(27,22,64,.06)"><div style="width:14px;height:64px;border-radius:7px;background:{BAR}"></div><div style="flex:1"><div style="font:600 22px Inter;letter-spacing:.06em;color:{ACC};text-transform:uppercase">{d}</div><div style="font-family:{J};font-weight:800;font-size:44px;color:{INK}">{p}</div></div></div>'
    return out
pages['ig3-chapters.png']=(W,H,f'''<div style="width:{W}px;height:{H}px;position:relative;overflow:hidden;background:#F8F8FC;font-family:Inter;color:{INK}">{brand()}
<div style="position:absolute;left:96px;top:230px;width:888px;display:flex;flex-direction:column;gap:20px">{kicker("Example: a 10-day Europe trip")}
<div style="font-family:{J};font-weight:800;font-size:84px;line-height:1.05;letter-spacing:-.02em">Your trip, sorted by place and day.</div>
<div style="font-size:36px;color:{MUTED}">Automatically. You just upload.</div></div>
<div style="position:absolute;left:96px;top:690px;width:888px;display:flex;flex-direction:column;gap:20px">{chapter_list()}</div></div>''')
# --- Pins 1000x1500 ---
PW,PH=1000,1500
pages['pin1-1000-photos.png']=(PW,PH,f'''<div style="width:{PW}px;height:{PH}px;position:relative;overflow:hidden;background:{GRAD};font-family:Inter">{ring(450,900,800,.16)}{ring(-260,-240,640,.12)}{brand(True,90,90)}
<div style="position:absolute;left:90px;top:330px;width:820px;display:flex;flex-direction:column;gap:36px">{kicker("4 simple steps","rgba(255,255,255,.8)")}
<div style="font-family:{J};font-weight:800;font-size:112px;line-height:1.02;letter-spacing:-.03em;color:#fff">What to do with 1,000+ trip photos</div>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:20px">{''.join(f'<div style="font:600 34px Inter;color:#fff">{i+1}. {h}</div>' for i,(h,_) in enumerate(tips))}</div></div>
<div style="position:absolute;left:90px;bottom:90px;background:#fff;color:{ACC};font:600 30px Inter;padding:20px 36px;border-radius:999px">tripleaf.app</div></div>''')
steps=[("Upload everything","Hundreds or thousands of photos, unsorted."),("We build the story","The best shots, grouped by day and place."),("Approve, then print","Check every page. Then it ships to your door.")]
pages['pin2-how-it-works.png']=(PW,PH,f'''<div style="width:{PW}px;height:{PH}px;position:relative;overflow:hidden;background:#F8F8FC;font-family:Inter;color:{INK}">{brand(False,90,90)}
<div style="position:absolute;left:90px;top:250px;width:820px;display:flex;flex-direction:column;gap:20px">{kicker("Travel photo book, the easy way")}
<div style="font-family:{J};font-weight:800;font-size:96px;line-height:1.04;letter-spacing:-.03em">Turn your camera roll into a photo book</div></div>
<div style="position:absolute;left:90px;top:740px;width:820px;display:flex;flex-direction:column;gap:24px">{''.join(f'<div style="display:flex;gap:30px;align-items:center;background:#fff;border-radius:18px;padding:34px 38px;box-shadow:0 2px 10px rgba(27,22,64,.06)"><div style="width:84px;height:84px;flex-shrink:0;border-radius:18px;background:{BAR};display:flex;align-items:center;justify-content:center;font-family:{J};font-weight:800;font-size:44px;color:#fff">{i+1}</div><div><div style="font-family:{J};font-weight:800;font-size:42px">{h}</div><div style="font-size:28px;color:{MUTED};margin-top:6px">{b}</div></div></div>' for i,(h,b) in enumerate(steps))}</div>
<div style="position:absolute;left:90px;bottom:80px;font:600 32px Inter;color:{ACC}">tripleaf.app</div></div>''')
pages['pin3-chapters.png']=(PW,PH,f'''<div style="width:{PW}px;height:{PH}px;position:relative;overflow:hidden;background:#F8F8FC;font-family:Inter;color:{INK}">{brand(False,90,90)}
<div style="position:absolute;left:90px;top:250px;width:820px;display:flex;flex-direction:column;gap:20px">{kicker("Example: a Europe trip photo book")}
<div style="font-family:{J};font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.03em">Your trip, sorted by place and day. Automatically.</div></div>
<div style="position:absolute;left:90px;top:760px;width:820px;display:flex;flex-direction:column;gap:20px">{chapter_list()}</div>
<div style="position:absolute;left:90px;bottom:70px;font:600 32px Inter;color:{ACC}">tripleaf.app</div></div>''')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for fn,(w,h,html) in pages.items():
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.set_content(f'<html><head>{HEAD}</head><body>{html}</body></html>',wait_until='networkidle')
            await pg.evaluate('document.fonts.ready'); await pg.screenshot(path=OUT+'/'+fn); print(fn)
        await b.close()
asyncio.run(main())
