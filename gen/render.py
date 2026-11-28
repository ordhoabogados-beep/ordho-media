# Renderiza las piezas de Ordho a JPEG (lo ejecuta GitHub Actions)
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from pieces import c05, stories, FEED, STORY
from viral import viral

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "fonts")
HEAD = f"""<meta charset="utf-8"><style>
@font-face {{ font-family:'Bodoni Moda'; src:url('file://{FONTS}/BodoniModa.ttf'); font-weight:400 900; }}
@font-face {{ font-family:'Inter'; src:url('file://{FONTS}/Inter.ttf'); font-weight:100 900; }}
body{{margin:0}} b{{font-weight:700}}
</style>"""

SETS = {
    "viral-4-frases": (viral, FEED, "viral-"),
    "semana-30nov/carrusel05": (c05, FEED, "carrusel05-"),
    "semana-30nov/historias": (stories, STORY, "historia-"),
}


def slug(t):
    t = t.lower()
    for a, b in [("á", "a"), ("é", "e"), ("í", "i"), ("ó", "o"), ("ú", "u"), ("ñ", "n")]:
        t = t.replace(a, b)
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t)).strip("-")


with sync_playwright() as p:
    br = p.chromium.launch()
    for folder, (fn, size, prefix) in SETS.items():
        out = os.path.join(ROOT, "media", folder)
        os.makedirs(out, exist_ok=True)
        pg = br.new_page(viewport={"width": size[0], "height": size[1]})
        for i, (markup, title) in enumerate(fn(), 1):
            tmp = os.path.join(out, "_tmp.html")
            open(tmp, "w").write(f"<!doctype html><html lang='es'><head>{HEAD}</head><body>{markup}</body></html>")
            pg.goto("file://" + tmp)
            pg.wait_for_timeout(300)
            name = f"{prefix}{i:02d}-{slug(title)}.jpg"
            pg.screenshot(path=os.path.join(out, name), type="jpeg", quality=92,
                          clip={"x": 0, "y": 0, "width": size[0], "height": size[1]})
            print(folder, name)
        os.remove(tmp)
        pg.close()
    br.close()
