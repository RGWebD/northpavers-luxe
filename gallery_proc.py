import json,os,shutil
from PIL import Image, ImageOps
from gallery_src import G
res=json.load(open('src/more/scored.json'))
os.makedirs('docs/assets/g',exist_ok=True); os.makedirs('src/gallery_raw',exist_ok=True)
out=[]
for n,(cat,src,alt) in enumerate(G,1):
    key=f"{n:03d}"
    if isinstance(src,str):
        f=f"docs/assets/img/{src[4:]}.webp"
    else:
        f='src/'+res[src]['f']; dst=f"src/gallery_raw/{key}{os.path.splitext(f)[1]}"
        if not os.path.exists(dst): shutil.copy(f,dst)
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    full=im.copy(); full.thumbnail((1800,1800),Image.LANCZOS)
    full.save(f"docs/assets/g/{key}.webp",quality=80,method=6)
    th=im.copy(); th.thumbnail((640,900),Image.LANCZOS)
    th.save(f"docs/assets/g/{key}-s.webp",quality=70,method=6)
    out.append(dict(k=key,c=cat,a=alt,w=full.size[0],h=full.size[1],tw=th.size[0],th=th.size[1]))
json.dump(out,open('gallery.json','w'),indent=0)
print(len(out))
