# Render de reels con el dúo Ordho: fondo SVG (Playwright) + personajes animados (PIL) + voz (Piper) -> MP4
import json, math, os, subprocess, sys, wave
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont
from art import *

W, H, FPS = 1080, 1920, 30
LIB = "/home/claude/chars/lib"
BODONI = "/home/claude/fonts/BodoniModa.ttf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"


def bodoni(size, opsz=28):
    f = ImageFont.truetype(BODONI, size)
    axes = f.get_variation_axes()
    vals = []
    for a in axes:
        n = a.get("name", b"")
        n = n.decode() if isinstance(n, bytes) else n
        vals.append(opsz if "ptical" in n or n.lower().startswith("opsz") else 520)
    f.set_variation_by_axes(vals)
    return f


def render_bg(svg_body, path):
    from playwright.sync_api import sync_playwright
    html = f"<html><body style='margin:0'>{svg(W, H, svg_body)}</body></html>"
    open("/tmp/bg.html", "w").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file:///tmp/bg.html"); pg.screenshot(path=path); b.close()


def wav_dur(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate()


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w_
    lines.append(cur)
    return lines


def char_img(name, height):
    im = Image.open(f"{LIB}/{name}.png").convert("RGBA")
    r = height / im.height
    return im.resize((int(im.width * r), height), Image.LANCZOS)


def make_reel(spec, audio_dir, out_mp4, work):
    os.makedirs(work, exist_ok=True)
    bg_path = f"{work}/bg.png"
    render_bg(spec["bg_svg"], bg_path)
    bg = Image.open(bg_path).convert("RGBA")
    lines = spec["lines"]
    gap, t = 0.35, spec.get("intro", 0.6)
    for l in lines:
        l["dur"] = wav_dur(f"{audio_dir}/{l['id']}.wav")
        l["t0"] = t; l["t1"] = t + l["dur"]; t = l["t1"] + gap
    end_card = 2.6
    total = t + end_card
    # audio: silencio + líneas en su tiempo
    filt, inputs = [], []
    for i, l in enumerate(lines):
        inputs += ["-i", f"{audio_dir}/{l['id']}.wav"]
        filt.append(f"[{i}:a]adelay={int(l['t0']*1000)}|{int(l['t0']*1000)},aresample=44100[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(lines))) + f"amix=inputs={len(lines)}:normalize=0,apad,atrim=0:{total:.2f},volume=1.25,alimiter=limit=0.89[out]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt + [mix]),
                    "-map", "[out]", "-c:a", "aac", "-b:a", "160k", f"{work}/audio.m4a"], check=True)

    CH = spec.get("char_h", 900)
    poses = {}
    def pose(n):
        if n not in poses: poses[n] = char_img(n, CH)
        return poses[n]
    f_title = bodoni(92, 28); f_cap = ImageFont.truetype(INTER_B, 50); f_who = ImageFont.truetype(INTER_SB, 34)
    f_end = bodoni(104, 28); f_small = ImageFont.truetype(INTER_SB, 38)
    pos = {"el": spec.get("el_x", 70), "ella": spec.get("ella_x", 560)}
    base_y = H - CH + 60

    tmp = out_mp4.replace(".mp4", ".video.tmp.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", f"{work}/audio.m4a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    nframes = int(total * FPS)
    prev = spec.get("preview")
    rng = [int(t_ * FPS) for t_ in prev] if prev else range(nframes)
    if prev:
        ff.stdin.close(); ff.wait(); os.remove(tmp) if os.path.exists(tmp) else None
    for fi in rng:
        ts = fi / FPS
        fr = bg.copy()
        d = ImageDraw.Draw(fr)
        cur = next((l for l in lines if l["t0"] - 0.15 <= ts <= l["t1"] + gap), None)
        in_end = ts >= total - end_card
        # personajes
        for who in ("el", "ella"):
            if in_end:
                n = spec["end_pose"][who]
            elif cur and cur["who"] == who:
                n = cur["pose"]
            else:
                said = [l for l in lines if l["who"] == who and l["t0"] <= ts]
                n = spec["idle"][who] if not said else spec["listen"][who]
            im = pose(n)
            enter = min(1, max(0, (ts - (0 if who == "el" else 0.25)) / 0.45))
            ease = 1 - (1 - enter) ** 3
            dx = int((1 - ease) * (-500 if who == "el" else 500))
            talking = cur and cur["who"] == who and cur["t0"] <= ts <= cur["t1"]
            bob = int(math.sin(ts * 2 * math.pi * (3.2 if talking else 0.6)) * (9 if talking else 4))
            x = pos[who] + (spec.get("w_adj", {}).get(n, 0)) + dx
            fr.alpha_composite(im, (x, base_y - abs(bob) if talking else base_y + bob))
        # título gancho
        if ts < spec.get("title_secs", 99) and not in_end:
            a = min(1, ts / 0.3)
            tl = wrap(d, spec["title"], f_title, 900)
            y = 300
            for line in tl:
                d.text((W // 2, y), line, font=f_title, fill=(243, 238, 232, int(255 * a)), anchor="ma")
                y += 100
        # subtítulo / globo
        if cur and not in_end and cur["t0"] <= ts:
            lines_t = wrap(d, cur["text"], f_cap, 820)
            bh = 60 + len(lines_t) * 64 + 50
            top = spec.get("cap_y", 720)
            col = (243, 238, 232, 255) if cur["who"] == "ella" else (176, 141, 87, 255)
            fg = (70, 24, 37)
            d.rounded_rectangle((90, top, W - 90, top + bh), radius=36, fill=col)
            tail_x = pos[cur["who"]] + 220
            d.polygon([(tail_x - 30, top + bh - 2), (tail_x + 30, top + bh - 2), (tail_x, top + bh + 50)], fill=col)
            d.text((130, top + 24), "Tu amiga abogada" if cur["who"] == "ella" else "Tu amigo abogado", font=f_who, fill=fg)
            y = top + 72
            for line in lines_t:
                d.text((130, y), line, font=f_cap, fill=fg); y += 64
        # cierre
        if in_end:
            a = min(1, (ts - (total - end_card)) / 0.4)
            d.text((W // 2, 360), spec["end_title"], font=f_end, fill=(243, 238, 232, int(255 * a)), anchor="ma")
            for k, sline in enumerate(spec["end_lines"]):
                d.text((W // 2, 520 + k * 58), sline, font=f_small, fill=(176, 141, 87, int(255 * a)), anchor="ma")
        if prev:
            fr.convert("RGB").save(f"{work}/frame_{fi:04d}.jpg", quality=88); continue
        ff.stdin.write(fr.convert("RGB").tobytes())
    if prev:
        return total
    ff.stdin.close(); ff.wait()
    if ff.returncode == 0:
        os.replace(tmp, out_mp4)
    return total
