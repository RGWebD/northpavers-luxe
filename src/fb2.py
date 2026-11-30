import asyncio, json, re
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(headless=False,executable_path="/usr/bin/google-chrome",args=["--disable-blink-features=AutomationControlled","--lang=en-US"])
    ctx=await b.new_context(locale="en-US",user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",viewport={"width":1366,"height":1000})
    im=set()
    for u in ["https://www.facebook.com/northpavershardscaping","https://www.facebook.com/northpavershardscaping/photos_by","https://www.facebook.com/northpavershardscaping/photos_albums"]:
      pg=await ctx.new_page()
      pg.on("response",lambda r: im.add(r.url) if ("fbcdn" in r.url and "t39.30808-6" in r.url) else None)
      await pg.goto(u,wait_until="domcontentloaded",timeout=60000); await pg.wait_for_timeout(5000)
      for i in range(30):
        try:
          c=pg.locator('[aria-label="Close"]').first
          if await c.count() and await c.is_visible(): await c.click(timeout=1500)
        except Exception: pass
        await pg.mouse.wheel(0,1800); await pg.wait_for_timeout(1200)
      t=await pg.content()
      for x in re.findall(r'https:\\?/\\?/scontent[^"\s]+t39\.30808-6[^"\s]+',t): im.add(x.replace('\\/','/').replace('&amp;','&'))
      await pg.screenshot(path="more/fb2_"+u.rsplit('/',1)[-1]+".png")
      print(u,len(im),flush=True); await pg.close()
    json.dump(sorted(im),open("more/fb2.json","w"),indent=0)
    await b.close()
asyncio.run(main())
