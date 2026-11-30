import asyncio, json, re
from playwright.async_api import async_playwright
U="https://www.google.com/maps/place/North+Pavers+Hardscape/@29.6171128,-82.3989449,17z/data=!4m6!3m5!1s0xa19d9209c7bd5069:0xccd5e8b571889596!8m2!3d29.6171128!4d-82.3989449!16s%2Fg%2F11l6xrjjlb?hl=en"
OUT="/workspace/northpavers-luxe/src/gmaps/"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(headless=True,executable_path="/usr/bin/google-chrome",args=["--lang=en-US"])
    ctx=await b.new_context(locale="en-US",user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36",viewport={"width":1400,"height":1000})
    pg=await ctx.new_page(); imgs=set()
    pg.on("response",lambda r: imgs.add(r.url) if "googleusercontent" in r.url else None)
    await pg.goto(U,timeout=60000); await pg.wait_for_selector("h1",timeout=30000); await pg.wait_for_timeout(4000)
    open(OUT+"overview.txt","w").write(await pg.evaluate("document.body.innerText"))
    await pg.screenshot(path=OUT+"overview.png")
    # hours expand
    try:
      await pg.click('[aria-label*="hours" i]',timeout=4000); await pg.wait_for_timeout(1500)
      open(OUT+"hours.txt","w").write(await pg.evaluate("document.body.innerText"))
    except Exception as e: print("hours",e)
    for tab in ["About","Reviews"]:
      try:
        await pg.click(f'button[role=tab][aria-label^="{tab}"]',timeout=6000); await pg.wait_for_timeout(3000)
        if tab=="Reviews":
          for i in range(25):
            await pg.evaluate("()=>{const s=[...document.querySelectorAll('div.m6QErb.DxyBCb')].pop(); if(s) s.scrollTop=s.scrollHeight}")
            await pg.wait_for_timeout(900)
          await pg.evaluate("()=>document.querySelectorAll('button.w8nwRe').forEach(b=>b.click())"); await pg.wait_for_timeout(1500)
          revs=await pg.evaluate("""()=>[...document.querySelectorAll('div.jftiEf')].map(e=>({name:(e.querySelector('.d4r55')||{}).innerText,stars:(e.querySelector('.kvMYJc')||{getAttribute:()=>''}).getAttribute('aria-label'),when:(e.querySelector('.rsqaWe')||{}).innerText,text:(e.querySelector('.wiI7pd')||{}).innerText,owner:(e.querySelector('.CDe7pd')||{}).innerText}))""")
          json.dump(revs,open(OUT+"reviews.json","w"),indent=1); print("reviews",len(revs))
        open(OUT+tab+".txt","w").write(await pg.evaluate("document.body.innerText"))
      except Exception as e: print(tab,e)
    # photos
    try:
      await pg.click('button[role=tab][aria-label^="Overview"]',timeout=5000); await pg.wait_for_timeout(2000)
      await pg.click('button[aria-label^="Photo of"], button.aoRNLd',timeout=8000); await pg.wait_for_timeout(4000)
      for i in range(40):
        await pg.evaluate("()=>{document.querySelectorAll('div.m6QErb').forEach(s=>s.scrollTop=s.scrollHeight)}"); await pg.wait_for_timeout(800)
      bg=await pg.evaluate("()=>[...document.querySelectorAll('[style*=googleusercontent]')].map(e=>e.getAttribute('style'))")
      for s in bg:
        for m in re.findall(r'url\("?([^")]+)',s): imgs.add(m)
      await pg.screenshot(path=OUT+"photos.png")
    except Exception as e: print("photos",e)
    json.dump(sorted(imgs),open(OUT+"imgs.json","w"),indent=0); print("imgs",len(imgs))
    await b.close()
asyncio.run(main())
