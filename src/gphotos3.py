import asyncio, json, re
from playwright.async_api import async_playwright
U="https://www.google.com/maps/place/North+Pavers+Hardscape/@29.6171128,-82.3989449,17z/data=!4m6!3m5!1s0xa19d9209c7bd5069:0xccd5e8b571889596!8m2!3d29.6171128!4d-82.3989449!16s%2Fg%2F11l6xrjjlb?hl=en"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(headless=False,executable_path="/usr/bin/google-chrome",args=["--lang=en-US"])
    ctx=await b.new_context(locale="en-US",user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36",viewport={"width":1400,"height":1000})
    pg=await ctx.new_page(); imgs=set()
    pg.on("response",lambda r: imgs.add(r.url.split('=')[0]) if "gps-cs-s" in r.url or "/p/AF1Q" in r.url else None)
    await pg.goto(U,timeout=60000); await pg.wait_for_selector("h1",timeout=30000); await pg.wait_for_timeout(3000)
    for sel in ['button:has-text("See photos")','button[aria-label*="Photo"]','text=636 Photos']:
      try: await pg.click(sel,timeout=5000); print("clicked",sel); break
      except Exception: pass
    await pg.wait_for_timeout(4000)
    await pg.screenshot(path="gmaps/ph1.png")
    try: await pg.click('text=See more photos',timeout=4000); await pg.wait_for_timeout(3000); print('more')
    except Exception as e: print('nomore')
    for i in range(260):
      try:
        await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(700)
      except Exception: break
      if i%20==0: print(i,len(imgs),flush=True)
    bg=await pg.evaluate("()=>[...document.querySelectorAll('[style*=googleusercontent],img[src*=googleusercontent]')].map(e=>e.getAttribute('style')||e.src)")
    for s in bg:
      for m in re.findall(r'(https://lh[0-9]\.googleusercontent\.com/[^")\s]+)',s):
        if 'gps-cs-s' in m or '/p/' in m: imgs.add(m.split('=')[0])
    await pg.screenshot(path="gmaps/ph4.png")
    json.dump(sorted(imgs),open("gmaps/imgs4.json","w"),indent=0); print("imgs",len(imgs))
    await b.close()
asyncio.run(main())
