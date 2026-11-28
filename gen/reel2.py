# Motor de reels v2 del dúo Ordho: cámara con zoom al que habla, subtítulos palabra a palabra,
# objetos que aparecen con rebote, efectos de sonido y música original de fondo.
import math, os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont
from art import *

W, H, FPS, SR = 1080, 1920, 30, 44100
LIB = os.environ.get("ORDHO_CHARS", "/home/claude/chars/lib")
BODONI = "/home/claude/fonts/BodoniModa.ttf"
INTER_XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
MARFIL, DORADO, ROSA, BORG, BORG_D = (243, 238, 232), (176, 141, 87), (216, 180, 171), (70, 24, 37), (51, 17, 27)


def bodoni(size, opsz=28):
    f = ImageFont.truetype(BODONI, size)
    vals = []
    for a in f.get_variation_axes():
        n = a.get("name", b""); n = n.decode() if isinstance(n, bytes) else n
        vals.append(opsz if ("ptical" in n or n.lower().startswith("opsz")) else 520)
    f.set_variation_by_axes(vals)
    return f


def svg_png(body, w, h, path, bg=False):
    from playwright.sync_api import sync_playwright
    html = f"<html><body style='margin:0;background:transparent'>{svg(w, h, body)}</body></html>"
    open("/tmp/svgpng.html", "w").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h})
        pg.goto("file:///tmp/svgpng.html"); pg.screenshot(path=path, omit_background=not bg); b.close()
    return Image.open(path).convert("RGBA")


def wav_read(p):
    with wave.open(p) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        sr = w.getframerate()
    if sr != SR:
        idx = np.arange(0, len(a), sr / SR); a = np.interp(idx, np.arange(len(a)), a)
    return a


# ---------- sonido original (sin licencias de terceros)
def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)


def sfx_pop():
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 900 * np.exp(-t * 18) + 300
    return 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.04)


def sfx_whoosh():
    n = int(0.32 * SR); rng = np.random.default_rng(3)
    x = rng.standard_normal(n)
    k = np.linspace(0, 1, n); shape = np.sin(np.pi * k) ** 2
    # filtro paso bajo móvil sencillo
    y = np.zeros(n); a = 0
    for i in range(n):
        c = 0.02 + 0.25 * k[i]
        a = a + c * (x[i] - a); y[i] = a
    return 0.35 * y * shape / (np.abs(y).max() + 1e-6)


def sfx_ding():
    n = int(0.9 * SR); t = np.arange(n) / SR
    return 0.28 * (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 1976 * t)) * env(n, 0.003, 0.35)


def music(total, bpm=96):
    n = int(total * SR); out = np.zeros(n)
    beat = 60 / bpm
    chords = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]  # Am7 Fmaj7 Cmaj7 G7
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    bar = 4 * beat
    t_ = 0.0; ci = 0
    while t_ < total:
        for b in range(4):  # acordes suaves tipo piano eléctrico en cada tiempo 1 y 3
            st = t_ + b * beat
            if st >= total: break
            i0 = int(st * SR); ln = int(min(beat * 2, total - st) * SR)
            if b in (0, 2):
                tt = np.arange(ln) / SR
                tone = sum(np.sin(2 * np.pi * hz(m) * tt) + 0.3 * np.sin(4 * np.pi * hz(m) * tt) for m in chords[ci])
                out[i0:i0 + ln] += 0.035 * tone * np.exp(-tt * 1.6)
            # bombo suave y "shaker"
            kl = int(0.18 * SR); kt = np.arange(kl) / SR
            if b in (0, 2) and i0 + kl < n:
                out[i0:i0 + kl] += 0.22 * np.sin(2 * np.pi * (55 + 90 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 14)
            hs = int((st + beat / 2) * SR); hl = int(0.05 * SR)
            if hs + hl < n:
                out[hs:hs + hl] += 0.03 * np.random.default_rng(b).standard_normal(hl) * np.exp(-np.arange(hl) / SR * 60)
        t_ += bar; ci = (ci + 1) % 4
    fade = int(1.0 * SR); out[-fade:] *= np.linspace(1, 0, fade)
    return out


# ---------- utilidades de dibujo
def char_img(name, height):
    im = Image.open(f"{LIB}/{name}.png").convert("RGBA")
    r = height / im.height
    return im.resize((int(im.width * r), height), Image.LANCZOS)


def ease_out_back(x):
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def word_times(text, t0, t1):
    ws = text.split()
    wt = [len(w.strip("¿?¡!.,…:")) + 2 for w in ws]
    tot = sum(wt); span = (t1 - t0) * 0.96
    out, acc = [], t0
    for w, k in zip(ws, wt):
        d = span * k / tot; out.append((w, acc, acc + d)); acc += d
    return out


def chunks(wtimes, maxw=4):
    res, cur = [], []
    for w in wtimes:
        cur.append(w)
        if len(cur) >= maxw or w[0][-1] in ".?!,:…":
            res.append(cur); cur = []
    if cur: res.append(cur)
    return res


def make_reel(spec, audio_dir, out_mp4, work):
    os.makedirs(work, exist_ok=True)
    bg = svg_png(spec["bg_svg"], W, H, f"{work}/bg.png", bg=True)
    props = {k: svg_png(v["svg"], v["w"], v["h"], f"{work}/prop_{k}.png") for k, v in spec["props"].items()}
    lines = spec["lines"]
    gap = spec.get("gap", 0.18); t = spec.get("intro", 1.4)
    voices = []
    for l in lines:
        a = wav_read(f"{audio_dir}/{l['id']}.wav")
        l["dur"] = len(a) / SR; l["t0"] = t; l["t1"] = t + l["dur"]; t = l["t1"] + gap
        voices.append(a)
        l["words"] = word_times(l["text"], l["t0"], l["t1"]); l["chunks"] = chunks(l["words"])
    end_card = 2.4; total = t + end_card
    # ---- audio
    n = int(total * SR); mix = np.zeros(n)
    for l, a in zip(lines, voices):
        i0 = int(l["t0"] * SR); mix[i0:i0 + len(a)] += a[: n - i0] * 1.0
    def add(sig, at, g=1.0):
        i0 = int(at * SR); e = min(n, i0 + len(sig)); mix[i0:e] += g * sig[: e - i0]
    add(sfx_whoosh(), 0.05); add(sfx_pop(), 0.35)
    for l in lines:
        add(sfx_whoosh(), max(0, l["t0"] - 0.22), 0.7)
        if l.get("prop"): add(sfx_pop(), l["t0"] + l["prop"].get("at", 0.2))
    add(sfx_ding(), total - end_card + 0.1)
    bed = music(total); duck = np.ones(n) * 1.0
    for l in lines:
        duck[int(l["t0"] * SR):int(l["t1"] * SR)] = 0.45
    k = int(0.15 * SR); duck = np.convolve(duck, np.ones(k) / k, mode="same")
    mix += bed * duck * spec.get("music_gain", 0.9)
    mix = np.tanh(mix * 1.1) * 0.89
    pcm = (mix * 32767).astype(np.int16)
    with wave.open(f"{work}/mix.wav", "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    # ---- vídeo
    CH = spec.get("char_h", 1250)
    cache = {}
    def pose(nm):
        if nm not in cache: cache[nm] = char_img(nm, CH)
        return cache[nm]
    posx = {"el": spec.get("el_x", -30), "ella": spec.get("ella_x", 560)}
    base_y = H - CH + spec.get("feet_off", 170)
    head = {who: (posx[who] + pose(spec["idle"][who]).width // 2, base_y + 230) for who in ("el", "ella")}
    f_title = bodoni(100, 28); f_head = bodoni(46, 11); f_cap = ImageFont.truetype(INTER_XB, 82)
    f_tag = ImageFont.truetype(INTER_B, 34); f_end = bodoni(120, 28); f_end2 = ImageFont.truetype(INTER_B, 42)

    def cam_at(ts):
        # devuelve zoom y centro; corte con transición corta al hablante
        if ts < lines[0]["t0"] - 0.2 or ts > total - end_card:
            return 1.0, (W / 2, H / 2)
        cur = None
        for l in lines:
            if ts >= l["t0"] - 0.2: cur = l
        hx, hy = head[cur["who"]]
        z = spec.get("zoom", 1.32) + 0.04 * clamp((ts - cur["t0"]) / max(cur["dur"], 0.1))
        cx = hx + (120 if cur["who"] == "el" else -120); cy = hy + 380
        p = clamp((ts - (cur["t0"] - 0.2)) / 0.22); p = 1 - (1 - p) ** 3
        idx = lines.index(cur)
        if idx == 0:
            pz, pc = 1.0, (W / 2, H / 2)
        else:
            pr = lines[idx - 1]; phx, phy = head[pr["who"]]
            pz, pc = spec.get("zoom", 1.32) + 0.04, (phx + (120 if pr["who"] == "el" else -120), phy + 380)
        z = pz + (z - pz) * p; cx = pc[0] + (cx - pc[0]) * p; cy = pc[1] + (cy - pc[1]) * p
        return z, (cx, cy)

    tmp = out_mp4.replace(".mp4", ".tmp.mp4")
    prev = spec.get("preview")
    frames = [int(x * FPS) for x in prev] if prev else range(int(total * FPS))
    ff = None
    if not prev:
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-i", f"{work}/mix.wav", "-c:v", "libx264", "-preset", "veryfast",
                               "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                               "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for fi in frames:
        ts = fi / FPS
        world = bg.copy()
        in_end = ts >= total - end_card
        cur = next((l for l in lines if l["t0"] - 0.2 <= ts <= l["t1"] + gap), None)
        for who in ("el", "ella"):
            if in_end: nm = spec["end_pose"][who]
            elif cur and cur["who"] == who: nm = cur["pose"]
            else:
                said = [l for l in lines if l["who"] == who and l["t0"] <= ts]
                nm = spec["listen"][who] if said else spec["idle"][who]
            im = pose(nm)
            enter = clamp((ts - (0.0 if who == "el" else 0.15)) / 0.5); e = ease_out_back(enter) if enter < 1 else 1
            dx = int((1 - e) * (-700 if who == "el" else 700))
            talking = cur and cur["who"] == who and cur["t0"] <= ts <= cur["t1"]
            bob = abs(math.sin(ts * 2 * math.pi * 2.6)) * 14 if talking else math.sin(ts * 2 * math.pi * 0.5) * 5
            sq = 1 + (0.012 * math.sin(ts * 2 * math.pi * 5.2) if talking else 0)
            if sq != 1:
                im = im.resize((int(im.width / sq), int(im.height * sq)))
            x = posx[who] + dx + (pose(spec["idle"][who]).width - im.width) // 2
            world.alpha_composite(im, (x, int(base_y - bob - (im.height - CH))))
        # cámara
        z, (cx, cy) = cam_at(ts)
        cw, chh = W / z, H / z
        x0 = clamp(cx - cw / 2, 0, W - cw); y0 = clamp(cy - chh / 2, 0, H - chh)
        fr = world.crop((int(x0), int(y0), int(x0 + cw), int(y0 + chh))).resize((W, H), Image.BILINEAR) if z > 1.001 else world.copy()
        # objetos que aparecen
        if cur and cur.get("prop") and not in_end:
            pr = cur["prop"]; pim = props[pr["name"]]
            p = clamp((ts - (cur["t0"] + pr.get("at", 0.2))) / 0.35)
            if p > 0:
                s = ease_out_back(p) if p < 1 else 1 + 0.02 * math.sin(ts * 6)
                im = pim.resize((max(1, int(pim.width * s)), max(1, int(pim.height * s))))
                fr.alpha_composite(im, (int(pr["x"] - im.width / 2), int(pr["y"] - im.height / 2)))
        d = ImageDraw.Draw(fr)
        # gancho y cabecera
        if not in_end:
            if ts < lines[0]["t0"] + 0.3:
                p = clamp(ts / 0.35); s = ease_out_back(p) if p < 1 else 1
                fnt = bodoni(max(10, int(100 * s)), 28) if p < 1 else f_title
                y = 330
                for ln in spec["title_lines"]:
                    d.text((W // 2, y), ln, font=fnt, fill=MARFIL, anchor="ma", stroke_width=4, stroke_fill=BORG_D); y += 112
            else:
                hw = d.textlength(spec["header"], font=f_head)
                d.rounded_rectangle((W / 2 - hw / 2 - 40, 225, W / 2 + hw / 2 + 40, 325), radius=50, fill=BORG_D, outline=DORADO, width=4)
                d.text((W // 2, 277), spec["header"], font=f_head, fill=MARFIL, anchor="mm")
        # subtítulos palabra por palabra
        if cur and not in_end and ts >= cur["t0"]:
            ch_ = next((c for c in cur["chunks"] if c[0][1] <= ts <= c[-1][2] + 0.15), cur["chunks"][-1] if ts > cur["t1"] else None)
            if ch_:
                words = [w for w, _, _ in ch_]
                # cortar en 2 líneas si es largo
                lines_w, row = [], []
                for w in words:
                    test = " ".join(row + [w])
                    if d.textlength(test, font=f_cap) + 14 * len(row) > 880 and row: lines_w.append(row); row = [w]
                    else: row.append(w)
                lines_w.append(row)
                y = spec.get("cap_y", 1130)
                tag = "TU AMIGO ABOGADO" if cur["who"] == "el" else "TU AMIGA ABOGADA"
                tw = d.textlength(tag, font=f_tag)
                d.rounded_rectangle((W / 2 - tw / 2 - 26, y - 78, W / 2 + tw / 2 + 26, y - 22), radius=28,
                                    fill=DORADO if cur["who"] == "el" else MARFIL)
                d.text((W // 2, y - 50), tag, font=f_tag, fill=BORG, anchor="mm")
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
                bw = max(d.textlength(" ".join(r), font=f_cap) + 14 * len(r) for r in lines_w)
                od.rounded_rectangle((W / 2 - bw / 2 - 40, y - 14, W / 2 + bw / 2 + 40, y + 96 * len(lines_w) + 10), radius=40, fill=BORG_D + (205,))
                fr.alpha_composite(ov); d = ImageDraw.Draw(fr)
                k = 0
                for row in lines_w:
                    txt = " ".join(row); lw = d.textlength(txt, font=f_cap) + 14 * (len(row) - 1); x = W / 2 - lw / 2
                    for w in row:
                        wt = ch_[k]; k += 1
                        active = wt[1] <= ts <= wt[2] + 0.05
                        col = DORADO if active else MARFIL
                        pop = 6 if active else 0
                        d.text((x, y - pop), w, font=f_cap, fill=col, stroke_width=5, stroke_fill=BORG_D)
                        x += d.textlength(w + " ", font=f_cap) + 14
                    y += 96
        if in_end:
            p = clamp((ts - (total - end_card)) / 0.35); s = ease_out_back(p) if p < 1 else 1
            d.text((W // 2, 380), "Guárdalo", font=bodoni(max(10, int(120 * s)), 28), fill=MARFIL, anchor="ma", stroke_width=4, stroke_fill=BORG_D)
            d.text((W // 2, 540), spec.get("end_line", "y envíaselo a quien lo necesita"), font=f_end2, fill=DORADO, anchor="ma")
            d.text((W // 2, 610), "@ordho_abogados", font=f_end2, fill=MARFIL, anchor="ma")
        rgb = fr.convert("RGB")
        if prev:
            rgb.save(f"{work}/frame_{fi:04d}.jpg", quality=88)
        else:
            ff.stdin.write(rgb.tobytes())
    if not prev:
        ff.stdin.close(); ff.wait()
        if ff.returncode == 0: os.replace(tmp, out_mp4)
    return total
