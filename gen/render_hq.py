import sys,os; sys.path.insert(0,'/home/claude/ordho')
from build import LOCAL_HEAD, slug
from playwright.sync_api import sync_playwright
from PIL import Image
from salario import salario
from pieces import FEED
OUT='/home/claude/ordho/out_salario'; os.makedirs(OUT,exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith('.jpg'): os.remove(os.path.join(OUT,f))
files=[]
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":FEED[0],"height":FEED[1]},device_scale_factor=2)
    for i,(m,t) in enumerate(salario(),1):
        open(OUT+'/_t.html','w').write(f"<!doctype html><html lang='es'><head>{LOCAL_HEAD}</head><body>{m}</body></html>")
        pg.goto('file://'+OUT+'/_t.html'); pg.wait_for_timeout(300)
        pg.screenshot(path=OUT+'/_t.png',clip={"x":0,"y":0,"width":FEED[0],"height":FEED[1]})
        im=Image.open(OUT+'/_t.png').convert('RGB').resize((1440,1800),Image.LANCZOS)
        n=f"salario-{i:02d}-{slug(t)}.jpg"; im.save(OUT+'/'+n,quality=97,subsampling=0); files.append(n)
    br.close()
ims=[Image.open(OUT+'/'+f).resize((360,450)) for f in files]
sh=Image.new('RGB',(370*4,460*2),'white')
for i,im in enumerate(ims): sh.paste(im,((i%4)*370,(i//4)*460))
sh.save('/home/claude/ordho/sheet_salario.png'); print(files)
