import asyncio, json, sys, re
from playwright.async_api import async_playwright
BASE=sys.argv[1] if len(sys.argv)>1 else "http://localhost:8765/"
TAG=sys.argv[2] if len(sys.argv)>2 else "r1"
PAGES=["","gallery.html","services.html","404.html"]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for W,H in [(1440,900),(390,844)]:
      for rm in ["no-preference","reduce"]:
        ctx=await b.new_context(viewport={"width":W,"height":H},reduced_motion=rm,device_scale_factor=1,has_touch=(W<500))
        for path in PAGES:
          pg=await ctx.new_page(); errs=[]
          pg.on("console",lambda m,errs=errs: errs.append(m.text) if m.type=="error" else None)
          pg.on("pageerror",lambda e,errs=errs: errs.append(str(e)))
          await pg.goto(BASE+path,wait_until="load",timeout=60000); await pg.wait_for_timeout(800)
          name=f"{TAG}_{'home' if not path else path[:-5]}_{W}_{'rm' if rm=='reduce' else 'mo'}"
          await pg.screenshot(path=f"shots/{name}_top.png")
          # scroll through to trigger lazy
          h=await pg.evaluate("document.body.scrollHeight")
          for y in range(0,h,600):
            await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(60)
          await pg.wait_for_timeout(800)
          r=await pg.evaluate("""()=>{
            const ov=document.documentElement.scrollWidth>window.innerWidth+1;
            const broken=[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.getAttribute("src")).map(i=>i.src);
            let ld=[];document.querySelectorAll('script[type="application/ld+json"]').forEach(s=>{try{JSON.parse(s.textContent);ld.push('ok')}catch(e){ld.push('BAD')}});
            const ph=/\\{[A-Z_]+\\}/.test(document.body.innerText);
            const hidden=[...document.querySelectorAll('.rv-up')].filter(e=>getComputedStyle(e).opacity<0.5).length;
            const srcs=[...document.images].map(i=>i.getAttribute('src')).filter(s=>s&&!/favicon/.test(s));
            const dup=srcs.filter((s,i)=>srcs.indexOf(s)!==i);
            const wide=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>window.innerWidth+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.hero-ph,.tiles,.sheen,.stage')}).slice(0,5).map(e=>e.className||e.tagName);
            return {ov,broken,ld,ph,hidden,dup,wide,h:document.body.scrollHeight}}""")
          print(name, json.dumps(r), "ERR:"+"|".join(errs)[:300] if errs else "")
          if not path:
            # signature shots
            top=await pg.evaluate("document.querySelector('.lay').offsetTop"); lh=await pg.evaluate("document.querySelector('.lay').offsetHeight")
            for frac in ([0.35,0.97] if rm!='reduce' else [0]):
              await pg.evaluate(f"window.scrollTo(0,{top}+({lh}-innerHeight)*{frac})"); await pg.wait_for_timeout(900)
              await pg.screenshot(path=f"shots/{name}_lay{int(frac*100)}.png")
            for sel in ['.about','.work','.svc','.reviews','.est']:
              y=await pg.evaluate(f"document.querySelector('{sel}').getBoundingClientRect().top+scrollY")
              await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(700)
              await pg.screenshot(path=f"shots/{name}_{sel[1:]}.png")
          elif path=="gallery.html":
            await pg.evaluate("window.scrollTo(0,document.querySelector('.gtools').offsetTop-70)"); await pg.wait_for_timeout(900)
            await pg.screenshot(path=f"shots/{name}_grid.png")
            await pg.click('.gf[data-f="pool"]'); await pg.wait_for_timeout(900)
            info=await pg.evaluate("()=>({n:[...document.querySelectorAll('.gi')].filter(e=>!e.hidden).length,hash:location.hash,txt:document.getElementById('gcount').textContent})")
            await pg.screenshot(path=f"shots/{name}_pool.png")
            await pg.click('.gf[data-f="all"]'); await pg.wait_for_timeout(500)
            await pg.locator('.gi a').nth(1).click(); await pg.wait_for_timeout(1800)
            a=await pg.evaluate("()=>({open:!document.getElementById('lb').hidden,cap:document.getElementById('lb-cap').textContent,n:document.getElementById('lb-n').textContent,full:document.getElementById('lb-img').src.split('/').pop(),nw:document.getElementById('lb-img').naturalWidth,focus:document.activeElement.id})")
            await pg.screenshot(path=f"shots/{name}_lb.png")
            if W<500:
              await pg.evaluate("""()=>{const s=document.getElementById('lb-stage');const mk=(x)=>new Touch({identifier:1,target:s,clientX:x,clientY:400});
                s.dispatchEvent(new TouchEvent('touchstart',{touches:[mk(300)],changedTouches:[mk(300)],bubbles:true}));
                s.dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[mk(150)],bubbles:true}));}""")
            else:
              await pg.keyboard.press("ArrowRight")
            await pg.wait_for_timeout(1500)
            b2=await pg.evaluate("()=>document.getElementById('lb-n').textContent")
            await pg.keyboard.press("ArrowLeft"); await pg.wait_for_timeout(300)
            b3=await pg.evaluate("()=>document.getElementById('lb-n').textContent")
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(400)
            c=await pg.evaluate("()=>({open:!document.getElementById('lb').hidden,focus:document.activeElement.tagName+'.'+(document.activeElement.closest('.gi')?'gi':'')})")
            print("  GAL", json.dumps(info), json.dumps(a), "next:",b2, "back:",b3, "after-esc:",json.dumps(c))
          elif path=="services.html":
            await pg.evaluate("window.scrollTo(0,document.querySelector('#driveways').offsetTop-80)"); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f"shots/{name}_sv.png")
          else: pass
          await pg.close()
        await ctx.close()
    await b.close()
asyncio.run(main())
