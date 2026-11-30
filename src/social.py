import asyncio, json, re, sys
from playwright.async_api import async_playwright
T=[("yelp","https://www.yelp.com/biz_photos/north-pavers-hardscaping-gainesville"),
   ("fb","https://www.facebook.com/northpavershardscaping/photos"),
   ("fbabout","https://www.facebook.com/northpavershardscaping/about"),
   ("ig","https://www.instagram.com/northpavershardscaping/"),
   ("lnk","https://lnk.bio/northpavershardscaping")]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(headless=True,executable_path="/usr/bin/google-chrome",args=["--lang=en-US","--disable-blink-features=AutomationControlled"])
    ctx=await b.new_context(locale="en-US",user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",viewport={"width":1366,"height":1000})
    for name,u in T:
      pg=await ctx.new_page(); imgs=[]
      pg.on("response",lambda r,imgs=imgs: imgs.append(r.url) if r.request.resource_type=="image" else None)
      try:
        await pg.goto(u,timeout=45000,wait_until="domcontentloaded"); await pg.wait_for_timeout(6000)
        for i in range(8):
          await pg.mouse.wheel(0,2500); await pg.wait_for_timeout(1200)
        open(f"social/{name}.txt","w").write(await pg.evaluate("document.body.innerText"))
        open(f"social/{name}.html","w").write(await pg.content())
        await pg.screenshot(path=f"social/{name}.png")
      except Exception as e: print(name,"ERR",str(e)[:100])
      json.dump(imgs,open(f"social/{name}_imgs.json","w"),indent=0)
      print(name,pg.url[:90],len(imgs),flush=True)
      await pg.close()
    await b.close()
asyncio.run(main())
