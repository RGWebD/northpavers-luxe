import asyncio, json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(headless=False,executable_path="/usr/bin/google-chrome",args=["--disable-blink-features=AutomationControlled"])
    ctx=await b.new_context(locale="en-US",user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",viewport={"width":1366,"height":1000})
    pg=await ctx.new_page(); im=set()
    pg.on("response",lambda r: im.add(r.url) if "bphoto" in r.url else None)
    for start in [0,30]:
      await pg.goto(f"https://www.yelp.com/biz_photos/north-pavers-hardscaping-gainesville?start={start}",wait_until="domcontentloaded",timeout=60000)
      await pg.wait_for_timeout(8000)
      for i in range(6): await pg.mouse.wheel(0,2000); await pg.wait_for_timeout(1000)
      await pg.screenshot(path=f"more/yelp{start}.png")
      t=await pg.content()
      import re
      for u in re.findall(r'https://s3-media\d\.fl\.yelpcdn\.com/bphoto/[A-Za-z0-9_-]+/[a-z0-9]+\.jpg',t): im.add(u)
      print(start,len(im),await pg.title())
    json.dump(sorted(im),open("more/yelp.json","w"),indent=0)
    await b.close()
asyncio.run(main())
