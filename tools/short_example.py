exec(open('week1.py').read().split('pages={}')[0])
W,H=1080,1920
def g(inner,bg=GRAD,dark=True): return (W,H,f'<div style="width:{W}px;height:{H}px;position:relative;overflow:hidden;background:{bg};font-family:Inter">{ring(500,1150,900,.15) if dark else ""}{ring(-300,-200,700,.12) if dark else ""}{brand(dark,96,140)}<div style="position:absolute;left:96px;right:96px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:40px">{inner}</div></div>')
T=lambda t,c="#fff",s=124: f'<div style="font-family:{J};font-weight:800;font-size:{s}px;line-height:1.02;letter-spacing:-.03em;color:{c}">{t}</div>'
P=lambda t,c="rgba(255,255,255,.85)",s=48: f'<div style="font-size:{s}px;line-height:1.4;color:{c}">{t}</div>'
pages={
's1.png':g(T("1,400 photos from one trip.")+P("Sound familiar?")),
's2.png':g(T("Looked at: maybe 6.",ACC,132),"#F8F8FC",False),
's3.png':g(T("Upload them all.",INK,110)+P("TripLeaf picks the best shots and sorts them by place and day. You check every page.",MUTED,50),"#F8F8FC",False),
's4.png':g(T("Ready before you unpack.")+f'<div style="align-self:flex-start;background:#fff;color:{ACC};font:600 44px Inter;padding:24px 44px;border-radius:999px">tripleaf.app</div>'),
}
import asyncio
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for fn,(w,h,html) in pages.items():
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.set_content(f'<html><head>{HEAD}</head><body>{html}</body></html>',wait_until='networkidle')
            await pg.evaluate('document.fonts.ready'); await pg.screenshot(path='short1/'+fn)
        await b.close()
asyncio.run(main())
