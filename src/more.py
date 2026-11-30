import asyncio, json, re
from playwright.async_api import async_playwright
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(headless=True,executable_path="/usr/bin/google-chrome",args=["--lang=en-US","--disable-blink-features=AutomationControlled"])
    ctx=await b.new_context(locale="en-US",user_agent=UA,viewport={"width":1366,"height":1000})
    # FB viewer walk
    fb=[]; pg=await ctx.new_page()
    await pg.goto("https://www.facebook.com/photo.php?fbid=122241563876062979&set=pb.61551889388359.-2207520000&type=3",wait_until="domcontentloaded",timeout=45000)
    await pg.wait_for_timeout(5000); await pg.screenshot(path="more/fb_viewer.png")
    seen=set()
    for i in range(150):
      try:
        src=await pg.evaluate("()=>{const im=[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>400).sort((a,b)=>b.naturalWidth*b.naturalHeight-a.naturalWidth*a.naturalHeight)[0];return im?im.src:null}")
      except Exception: src=None
      if src and src not in seen: seen.add(src); fb.append(src)
      try:
        await pg.keyboard.press("Escape") if i==0 else None
        nxt=pg.locator('[aria-label="Next photo"]').first
        if await nxt.count(): await nxt.click(timeout=3000)
        else: await pg.keyboard.press("ArrowRight")
      except Exception as e: await pg.keyboard.press("ArrowRight")
      await pg.wait_for_timeout(1300)
      if i%20==0: print("fb",i,len(fb),pg.url[:80],flush=True)
    json.dump(fb,open("more/fb_walk.json","w"),indent=0); print("fb total",len(fb))
    await pg.close()
    # IG posts
    ig=[]; pg=await ctx.new_page()
    pg.on("response",lambda r: ig.append(r.url) if ("cdninstagram" in r.url and r.request.resource_type=="image") else None)
    for sc in ['DY06SFxpMh0','DY06tv5Fh68','DY5375Ts9py','DY54hcMM7AZ','DY55DZXs207','DYCbEqzpbg9','DYCbrXJJEhp','DZSqcvjJPvV','Dc11-Y8JfCL','Dc11FITpd5s','Dc131itJ1sD','Dc13PqkpCgE']:
      try:
        await pg.goto(f"https://www.instagram.com/p/{sc}/",wait_until="domcontentloaded",timeout=40000); await pg.wait_for_timeout(4000)
        for k in range(12):
          n=pg.locator('button[aria-label="Next"]').first
          if await n.count()==0: break
          await n.click(timeout=3000); await pg.wait_for_timeout(900)
        cap=await pg.evaluate("()=>{const m=document.querySelector('meta[property=\"og:description\"]');return m?m.content:''}")
        open("more/ig_caps.txt","a").write(sc+"\t"+cap+"\n")
        print("ig",sc,len(ig),flush=True)
      except Exception as e: print("ig err",sc,str(e)[:80])
    json.dump(ig,open("more/ig_resp.json","w"),indent=0)
    await b.close()
asyncio.run(main())
