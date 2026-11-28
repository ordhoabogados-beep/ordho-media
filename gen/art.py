# Ilustraciones SVG de escena para Ordho (paleta del manual)
import random

B = "#461825"   # borgoña
BD = "#33111B"  # borgoña oscuro (sombra)
BL = "#6A2A3B"  # borgoña claro
M = "#F3EEE8"   # marfil
MD = "#E4DBD0"  # marfil sombra
G = "#B08D57"   # dorado (sobre borgoña)
GD = "#8A6A3A"  # dorado (sobre marfil)
T = "#161214"   # tinta
R = "#D8B4AB"   # rosa palo


def svg(w, h, body, x=0, y=0, extra=""):
    return (f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:{x}px;top:{y}px;{extra}">{body}</svg>')


def confetti(w, h, n, colors, seed=1, avoid=None):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        cx, cy = rnd.uniform(0, w), rnd.uniform(0, h)
        if avoid and any(a[0] < cx < a[2] and a[1] < cy < a[3] for a in avoid):
            continue
        c = rnd.choice(colors)
        k = rnd.random()
        rot = rnd.uniform(0, 180)
        if k < 0.4:
            out.append(f'<rect x="{cx:.0f}" y="{cy:.0f}" width="{rnd.uniform(10,22):.0f}" height="{rnd.uniform(5,9):.0f}" rx="2" fill="{c}" transform="rotate({rot:.0f} {cx:.0f} {cy:.0f})"/>')
        elif k < 0.7:
            out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rnd.uniform(4,9):.0f}" fill="{c}"/>')
        elif k < 0.88:
            s = rnd.uniform(9, 16)
            out.append(f'<path d="M{cx:.0f} {cy-s:.0f} L{cx+s*0.3:.0f} {cy-s*0.3:.0f} L{cx+s:.0f} {cy:.0f} L{cx+s*0.3:.0f} {cy+s*0.3:.0f} L{cx:.0f} {cy+s:.0f} L{cx-s*0.3:.0f} {cy+s*0.3:.0f} L{cx-s:.0f} {cy:.0f} L{cx-s*0.3:.0f} {cy-s*0.3:.0f}Z" fill="{c}"/>')
        else:
            out.append(f'<path d="M{cx:.0f} {cy:.0f} q12 -14 24 0 t24 0" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round" transform="rotate({rot:.0f} {cx:.0f} {cy:.0f})"/>')
    return "".join(out)


def frame(w, h, color, inset=30, gap=12, r=34):
    a = inset
    b = inset + gap
    return (f'<rect x="{a}" y="{a}" width="{w-2*a}" height="{h-2*a}" rx="{r}" fill="none" stroke="{color}" stroke-width="2.5"/>'
            f'<rect x="{b}" y="{b}" width="{w-2*b}" height="{h-2*b}" rx="{r-gap}" fill="none" stroke="{color}" stroke-width="1.5"/>')


def receipt(x, y, s=1.0, stamp=True, rot=-6, line_color=None):
    lc = line_color or MD
    w, h = 300 * s, 420 * s
    zig = " ".join(f"L{x + i*w/12:.0f} {y+h + (14*s if i % 2 else 0):.0f}" for i in range(13))
    lines = "".join(f'<rect x="{x+34*s:.0f}" y="{y+(110+i*42)*s:.0f}" width="{(232 - (i%3)*50)*s:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="{lc}"/>' for i in range(5))
    body = (f'<g transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})">'
            f'<rect x="{x+14:.0f}" y="{y+16:.0f}" width="{w:.0f}" height="{h:.0f}" rx="6" fill="{BD}" opacity="0.35"/>'
            f'<path d="M{x:.0f} {y:.0f} h{w:.0f} v{h:.0f} {zig} Z" fill="{M}"/>'
            f'<rect x="{x+34*s:.0f}" y="{y+40*s:.0f}" width="{120*s:.0f}" height="{18*s:.0f}" rx="{9*s:.0f}" fill="{B}"/>'
            f'<rect x="{x+34*s:.0f}" y="{y+72*s:.0f}" width="{80*s:.0f}" height="{10*s:.0f}" rx="5" fill="{MD}"/>'
            f'{lines}'
            f'<rect x="{x+34*s:.0f}" y="{y+340*s:.0f}" width="{232*s:.0f}" height="{3*s:.0f}" fill="{B}"/>'
            f'<rect x="{x+34*s:.0f}" y="{y+360*s:.0f}" width="{90*s:.0f}" height="{16*s:.0f}" rx="{8*s:.0f}" fill="{B}"/>'
            f'<rect x="{x+190*s:.0f}" y="{y+360*s:.0f}" width="{76*s:.0f}" height="{16*s:.0f}" rx="{8*s:.0f}" fill="{B}"/>')
    if stamp:
        cx, cy = x + w * 0.52, y + h * 0.5
        body += (f'<g transform="rotate(-14 {cx:.0f} {cy:.0f})" opacity="0.95">'
                 f'<rect x="{cx-140*s:.0f}" y="{cy-46*s:.0f}" width="{280*s:.0f}" height="{92*s:.0f}" rx="{14*s:.0f}" fill="none" stroke="{GD}" stroke-width="{7*s:.0f}"/>'
                 f'<rect x="{cx-128*s:.0f}" y="{cy-34*s:.0f}" width="{256*s:.0f}" height="{68*s:.0f}" rx="{8*s:.0f}" fill="none" stroke="{GD}" stroke-width="{2.5*s:.1f}"/>'
                 f'<text x="{cx:.0f}" y="{cy+19*s:.0f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{54*s:.0f}" letter-spacing="{6*s:.0f}" fill="{GD}">PAGADO</text></g>')
    return body + "</g>"


def hourglass(x, y, s=1.0, c=G, sand=M, frame_c=None):
    fc = frame_c or c
    w, h = 140 * s, 220 * s
    return (f'<g>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{16*s:.0f}" rx="{6*s:.0f}" fill="{fc}"/>'
            f'<rect x="{x:.0f}" y="{y+h-16*s:.0f}" width="{w:.0f}" height="{16*s:.0f}" rx="{6*s:.0f}" fill="{fc}"/>'
            f'<path d="M{x+16*s:.0f} {y+16*s:.0f} C{x+16*s:.0f} {y+90*s:.0f} {x+62*s:.0f} {y+96*s:.0f} {x+62*s:.0f} {y+110*s:.0f} C{x+62*s:.0f} {y+124*s:.0f} {x+16*s:.0f} {y+130*s:.0f} {x+16*s:.0f} {y+h-16*s:.0f} '
            f'L{x+w-16*s:.0f} {y+h-16*s:.0f} C{x+w-16*s:.0f} {y+130*s:.0f} {x+78*s:.0f} {y+124*s:.0f} {x+78*s:.0f} {y+110*s:.0f} C{x+78*s:.0f} {y+96*s:.0f} {x+w-16*s:.0f} {y+90*s:.0f} {x+w-16*s:.0f} {y+16*s:.0f} Z" fill="none" stroke="{c}" stroke-width="{5*s:.0f}"/>'
            f'<path d="M{x+36*s:.0f} {y+60*s:.0f} Q{x+70*s:.0f} {y+70*s:.0f} {x+104*s:.0f} {y+60*s:.0f} Q{x+86*s:.0f} {y+96*s:.0f} {x+70*s:.0f} {y+104*s:.0f} Q{x+54*s:.0f} {y+96*s:.0f} {x+36*s:.0f} {y+60*s:.0f}Z" fill="{sand}"/>'
            f'<rect x="{x+68*s:.0f}" y="{y+104*s:.0f}" width="{4*s:.0f}" height="{80*s:.0f}" fill="{sand}"/>'
            f'<path d="M{x+30*s:.0f} {y+h-18*s:.0f} Q{x+70*s:.0f} {y+150*s:.0f} {x+110*s:.0f} {y+h-18*s:.0f}Z" fill="{sand}"/></g>')


def folder(x, y, s=1.0, c=B, label="HISTORIAL", lc=M, paper=M):
    w, h = 320 * s, 230 * s
    return (f'<g><rect x="{x+20*s:.0f}" y="{y-26*s:.0f}" width="{w-60*s:.0f}" height="{h:.0f}" rx="{10*s:.0f}" fill="{paper}" stroke="{MD}" stroke-width="2"/>'
            f'<rect x="{x+44*s:.0f}" y="{y}" width="{150*s:.0f}" height="{9*s:.0f}" rx="4" fill="{MD}"/>'
            f'<path d="M{x} {y+14*s:.0f} q0 -14 14 -14 h{100*s:.0f} l{20*s:.0f} {24*s:.0f} h{w-134*s:.0f} q14 0 14 14 v{h-40*s:.0f} q0 14 -14 14 h{-(w-28*s):.0f} q-14 0 -14 -14 Z" fill="{c}"/>'
            f'<text x="{x+w/2:.0f}" y="{y+h*0.62:.0f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{30*s:.0f}" letter-spacing="{4*s:.0f}" fill="{lc}">{label}</text></g>')


def magnifier(x, y, s=1.0, c=G, glass=None):
    gl = glass or "rgba(243,238,232,0.18)"
    return (f'<g transform="rotate(-20 {x:.0f} {y:.0f})"><circle cx="{x:.0f}" cy="{y:.0f}" r="{80*s:.0f}" fill="{gl}" stroke="{c}" stroke-width="{16*s:.0f}"/>'
            f'<path d="M{x-40*s:.0f} {y-30*s:.0f} q20 -26 50 -26" stroke="{M}" stroke-width="{8*s:.0f}" fill="none" stroke-linecap="round" opacity="0.8"/>'
            f'<rect x="{x-14*s:.0f}" y="{y+88*s:.0f}" width="{28*s:.0f}" height="{120*s:.0f}" rx="{12*s:.0f}" fill="{c}"/></g>')


def lock(x, y, s=1.0, c=G, body_c=None):
    bc = body_c or c
    return (f'<g><path d="M{x+22*s:.0f} {y+50*s:.0f} v-18 a{28*s:.0f} {28*s:.0f} 0 0 1 {56*s:.0f} 0 v18" fill="none" stroke="{c}" stroke-width="{9*s:.0f}"/>'
            f'<rect x="{x:.0f}" y="{y+48*s:.0f}" width="{100*s:.0f}" height="{78*s:.0f}" rx="{14*s:.0f}" fill="{bc}"/>'
            f'<circle cx="{x+50*s:.0f}" cy="{y+80*s:.0f}" r="{9*s:.0f}" fill="{M}"/><rect x="{x+46*s:.0f}" y="{y+84*s:.0f}" width="{8*s:.0f}" height="{22*s:.0f}" rx="3" fill="{M}"/></g>')


def check(x, y, s=1.0, c=G, fg=B):
    return (f'<g><circle cx="{x:.0f}" cy="{y:.0f}" r="{26*s:.0f}" fill="{c}"/>'
            f'<path d="M{x-12*s:.0f} {y:.0f} l{8*s:.0f} {9*s:.0f} l{16*s:.0f} {-18*s:.0f}" stroke="{fg}" stroke-width="{6*s:.0f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def warn(x, y, s=1.0, c=G, fg=B):
    return (f'<g><path d="M{x:.0f} {y-28*s:.0f} L{x+30*s:.0f} {y+24*s:.0f} L{x-30*s:.0f} {y+24*s:.0f}Z" fill="{c}" stroke="{c}" stroke-width="{6*s:.0f}" stroke-linejoin="round"/>'
            f'<rect x="{x-3.5*s:.0f}" y="{y-12*s:.0f}" width="{7*s:.0f}" height="{20*s:.0f}" rx="3" fill="{fg}"/><circle cx="{x:.0f}" cy="{y+15*s:.0f}" r="{4*s:.0f}" fill="{fg}"/></g>')


def phone(x, y, s=1.0, screen=M, body=T, content=""):
    w, h = 260 * s, 520 * s
    return (f'<g><rect x="{x+10:.0f}" y="{y+14:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{40*s:.0f}" fill="{BD}" opacity="0.35"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{40*s:.0f}" fill="{body}"/>'
            f'<rect x="{x+14*s:.0f}" y="{y+14*s:.0f}" width="{w-28*s:.0f}" height="{h-28*s:.0f}" rx="{30*s:.0f}" fill="{screen}"/>'
            f'<rect x="{x+w/2-36*s:.0f}" y="{y+26*s:.0f}" width="{72*s:.0f}" height="{14*s:.0f}" rx="{7*s:.0f}" fill="{body}"/>'
            f'{content}</g>')


def calendar(x, y, s=1.0, top=B, day="8", month="DIC", paper=M, txt=B, dot=None):
    w, h = 300 * s, 320 * s
    rings = "".join(f'<rect x="{x+(70+i*80)*s:.0f}" y="{y-20*s:.0f}" width="{14*s:.0f}" height="{46*s:.0f}" rx="{7*s:.0f}" fill="{GD}"/>' for i in range(3))
    return (f'<g><rect x="{x+12:.0f}" y="{y+14:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{24*s:.0f}" fill="{BD}" opacity="0.3"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{24*s:.0f}" fill="{paper}"/>'
            f'<path d="M{x:.0f} {y+24*s:.0f} q0 -24 24 -24 h{w-48*s:.0f} q24 0 24 24 v{66*s:.0f} h{-w:.0f}Z" fill="{top}"/>'
            f'<text x="{x+w/2:.0f}" y="{y+64*s:.0f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{36*s:.0f}" letter-spacing="{6*s:.0f}" fill="{M}">{month}</text>'
            f'<text x="{x+w/2:.0f}" y="{y+262*s:.0f}" text-anchor="middle" font-family="Bodoni Moda" font-weight="600" font-size="{170*s:.0f}" fill="{txt}" style="font-optical-sizing:none;font-variation-settings:\'opsz\' 11,\'wght\' 560">{day}</text>'
            f'{rings}</g>')


def candle(x, y, s=1.0, c=M, flame=G):
    return (f'<g><path d="M{x:.0f} {y-40*s:.0f} q{-16*s:.0f} {22*s:.0f} 0 {36*s:.0f} q{16*s:.0f} {-14*s:.0f} 0 {-36*s:.0f}Z" fill="{flame}"/>'
            f'<ellipse cx="{x:.0f}" cy="{y-12*s:.0f}" rx="{22*s:.0f}" ry="{26*s:.0f}" fill="{flame}" opacity="0.18"/>'
            f'<rect x="{x-1.5*s:.0f}" y="{y-6*s:.0f}" width="{3*s:.0f}" height="{10*s:.0f}" fill="{T}"/>'
            f'<rect x="{x-18*s:.0f}" y="{y+4*s:.0f}" width="{36*s:.0f}" height="{130*s:.0f}" rx="{6*s:.0f}" fill="{c}"/>'
            f'<rect x="{x-18*s:.0f}" y="{y+4*s:.0f}" width="{10*s:.0f}" height="{130*s:.0f}" rx="{5*s:.0f}" fill="#ffffff" opacity="0.25"/></g>')


def speaker(x, y, s=1.0, c=T, cone=BL, waves=G):
    w, h = 280 * s, 420 * s
    wv = "".join(f'<path d="M{x+w+30*s+i*44*s:.0f} {y+90*s-i*30*s:.0f} q{40*s+i*16*s:.0f} {120*s+i*30*s:.0f} 0 {240*s+i*60*s:.0f}" stroke="{waves}" stroke-width="{9*s:.0f}" fill="none" stroke-linecap="round"/>' for i in range(3))
    wv += "".join(f'<path d="M{x-30*s-i*44*s:.0f} {y+90*s-i*30*s:.0f} q{-(40*s+i*16*s):.0f} {120*s+i*30*s:.0f} 0 {240*s+i*60*s:.0f}" stroke="{waves}" stroke-width="{9*s:.0f}" fill="none" stroke-linecap="round"/>' for i in range(3))
    return (f'<g>{wv}<rect x="{x+12:.0f}" y="{y+16:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{30*s:.0f}" fill="{BD}" opacity="0.35"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{30*s:.0f}" fill="{c}"/>'
            f'<circle cx="{x+w/2:.0f}" cy="{y+110*s:.0f}" r="{54*s:.0f}" fill="{cone}"/><circle cx="{x+w/2:.0f}" cy="{y+110*s:.0f}" r="{20*s:.0f}" fill="{T}"/>'
            f'<circle cx="{x+w/2:.0f}" cy="{y+290*s:.0f}" r="{96*s:.0f}" fill="{cone}"/><circle cx="{x+w/2:.0f}" cy="{y+290*s:.0f}" r="{60*s:.0f}" fill="{BD}"/><circle cx="{x+w/2:.0f}" cy="{y+290*s:.0f}" r="{24*s:.0f}" fill="{T}"/></g>')


def lights(w, y, n=9, wire=M, bulbs=(G, R, M), sag=60):
    pts = []
    out = [f'<path d="M0 {y} Q{w/2:.0f} {y+sag*2} {w} {y}" stroke="{wire}" stroke-width="3" fill="none" opacity="0.7"/>']
    for i in range(1, n + 1):
        t = i / (n + 1)
        bx = w * t
        by = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + sag * 2) + t ** 2 * y
        c = bulbs[i % len(bulbs)]
        out.append(f'<rect x="{bx-7:.0f}" y="{by-2:.0f}" width="14" height="14" rx="3" fill="{wire}" opacity="0.8"/>'
                   f'<ellipse cx="{bx:.0f}" cy="{by+30:.0f}" rx="15" ry="22" fill="{c}"/>'
                   f'<ellipse cx="{bx:.0f}" cy="{by+30:.0f}" rx="34" ry="40" fill="{c}" opacity="0.15"/>')
    return "".join(out)


def elevator(x, y, s=1.0, c=MD, door=M, frame_c=GD):
    w, h = 420 * s, 620 * s
    return (f'<g><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{14*s:.0f}" fill="{frame_c}"/>'
            f'<rect x="{x+22*s:.0f}" y="{y+22*s:.0f}" width="{w/2-26*s:.0f}" height="{h-22*s:.0f}" fill="{door}"/>'
            f'<rect x="{x+w/2+4*s:.0f}" y="{y+22*s:.0f}" width="{w/2-26*s:.0f}" height="{h-22*s:.0f}" fill="{door}"/>'
            f'<rect x="{x+w/2-2*s:.0f}" y="{y+22*s:.0f}" width="{4*s:.0f}" height="{h-22*s:.0f}" fill="{frame_c}"/>'
            f'<rect x="{x+w+30*s:.0f}" y="{y+250*s:.0f}" width="{56*s:.0f}" height="{120*s:.0f}" rx="{12*s:.0f}" fill="{frame_c}"/>'
            f'<circle cx="{x+w+58*s:.0f}" cy="{y+285*s:.0f}" r="{14*s:.0f}" fill="{M}"/><circle cx="{x+w+58*s:.0f}" cy="{y+335*s:.0f}" r="{14*s:.0f}" fill="{M}"/>'
            f'<path d="M{x+w+52*s:.0f} {y+289*s:.0f} l6 -8 l6 8" stroke="{frame_c}" stroke-width="3" fill="none"/>'
            f'<path d="M{x+w+52*s:.0f} {y+331*s:.0f} l6 8 l6 -8" stroke="{frame_c}" stroke-width="3" fill="none"/></g>')


def paw(x, y, s=1.0, c=B, rot=0):
    return (f'<g transform="rotate({rot} {x:.0f} {y:.0f})"><ellipse cx="{x:.0f}" cy="{y+14*s:.0f}" rx="{22*s:.0f}" ry="{18*s:.0f}" fill="{c}"/>'
            f'<circle cx="{x-24*s:.0f}" cy="{y-10*s:.0f}" r="{9*s:.0f}" fill="{c}"/><circle cx="{x-8*s:.0f}" cy="{y-22*s:.0f}" r="{9*s:.0f}" fill="{c}"/>'
            f'<circle cx="{x+8*s:.0f}" cy="{y-22*s:.0f}" r="{9*s:.0f}" fill="{c}"/><circle cx="{x+24*s:.0f}" cy="{y-10*s:.0f}" r="{9*s:.0f}" fill="{c}"/></g>')


def dog(x, y, s=1.0, c=B, ear=BD, collar=G):
    # perro sentado de perfil, silueta simple
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s})">'
            f'<path d="M40 300 C20 220 40 160 90 140 C80 110 85 70 120 50 C150 30 200 40 215 75 C240 80 255 95 250 112 C245 126 225 130 205 128 C200 150 190 165 175 175 C200 220 210 260 205 300 Z" fill="{c}"/>'
            f'<path d="M150 55 C135 70 130 110 150 125 C162 110 165 75 150 55Z" fill="{ear}"/>'
            f'<circle cx="196" cy="88" r="7" fill="{M}"/>'
            f'<ellipse cx="248" cy="104" rx="10" ry="8" fill="{T}"/>'
            f'<path d="M100 150 C130 165 165 165 185 150" stroke="{collar}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<circle cx="150" cy="172" r="12" fill="{collar}"/>'
            f'<path d="M40 300 C10 300 0 270 20 255" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<rect x="90" y="285" width="40" height="22" rx="10" fill="{ear}"/><rect x="160" y="285" width="40" height="22" rx="10" fill="{ear}"/></g>')


def price_tag(x, y, s=1.0, c=M, txt="$49.900", tc=B, rot=-8, hole=B):
    w, h = 340 * s, 170 * s
    return (f'<g transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})">'
            f'<path d="M{x+60*s:.0f} {y+10:.0f} h{w-60*s:.0f} v{h:.0f} h{-(w-60*s):.0f} L{x:.0f} {y+h/2+10:.0f}Z" fill="{BD}" opacity="0.3"/>'
            f'<path d="M{x+60*s:.0f} {y:.0f} h{w-60*s:.0f} v{h:.0f} h{-(w-60*s):.0f} L{x:.0f} {y+h/2:.0f}Z" fill="{c}"/>'
            f'<circle cx="{x+48*s:.0f}" cy="{y+h/2:.0f}" r="{12*s:.0f}" fill="{hole}"/>'
            f'<text x="{x+w/2+34*s:.0f}" y="{y+h/2+22*s:.0f}" text-anchor="middle" font-family="Bodoni Moda" font-weight="600" font-size="{62*s:.0f}" fill="{tc}" style="font-optical-sizing:none;font-variation-settings:\'opsz\' 11,\'wght\' 560">{txt}</text></g>')


def shelf(x, y, w, c=GD, items=True):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="6" fill="{c}"/>'
    if items:
        cols = [B, R, BL, M, G]
        bx = x + 30
        for i in range(int(w // 130)):
            hh = [180, 140, 210, 160, 120][i % 5]
            out += f'<rect x="{bx}" y="{y-hh}" width="100" height="{hh}" rx="14" fill="{cols[i % 5]}"/>'
            out += f'<rect x="{bx+18}" y="{y-hh+30}" width="64" height="40" rx="8" fill="{M}" opacity="0.55"/>'
            bx += 130
    return out


def document(x, y, s=1.0, title="PAGARÉ", blanks=True, rot=4, paper=M, ink=B):
    w, h = 440 * s, 560 * s
    rows = ""
    labels = ["Valor", "Fecha", "Intereses", "Firma"]
    for i, lb in enumerate(labels):
        yy = y + (170 + i * 92) * s
        rows += (f'<text x="{x+40*s:.0f}" y="{yy:.0f}" font-family="Inter" font-weight="600" font-size="{26*s:.0f}" fill="{ink}">{lb}</text>'
                 f'<rect x="{x+190*s:.0f}" y="{yy-6*s:.0f}" width="{210*s:.0f}" height="{3*s:.0f}" fill="{ink}" opacity="0.6"/>')
    return (f'<g transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})">'
            f'<rect x="{x+14:.0f}" y="{y+16:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{14*s:.0f}" fill="{BD}" opacity="0.3"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{14*s:.0f}" fill="{paper}"/>'
            f'<rect x="{x+18*s:.0f}" y="{y+18*s:.0f}" width="{w-36*s:.0f}" height="{h-36*s:.0f}" rx="{8*s:.0f}" fill="none" stroke="{GD}" stroke-width="2"/>'
            f'<text x="{x+w/2:.0f}" y="{y+96*s:.0f}" text-anchor="middle" font-family="Bodoni Moda" font-weight="600" font-size="{(54 if len(title) <= 8 else 54*9/len(title))*s:.0f}" letter-spacing="{4*s:.0f}" fill="{ink}" style="font-optical-sizing:none;font-variation-settings:\'opsz\' 11,\'wght\' 560">{title}</text>'
            f'{rows}</g>')


def pen(x, y, s=1.0, rot=35, c=T, tip=G):
    return (f'<g transform="rotate({rot} {x:.0f} {y:.0f})"><rect x="{x-14*s:.0f}" y="{y-200*s:.0f}" width="{28*s:.0f}" height="{200*s:.0f}" rx="{12*s:.0f}" fill="{c}"/>'
            f'<rect x="{x-14*s:.0f}" y="{y-160*s:.0f}" width="{28*s:.0f}" height="{14*s:.0f}" fill="{tip}"/>'
            f'<path d="M{x-14*s:.0f} {y-4*s:.0f} L{x:.0f} {y+44*s:.0f} L{x+14*s:.0f} {y-4*s:.0f}Z" fill="{tip}"/></g>')


def cup(x, y, s=1.0, c=M, coffee=BL, steam=G):
    return (f'<g><path d="M{x+60*s:.0f} {y-30*s:.0f} q-20 -30 0 -60 M{x+100*s:.0f} {y-30*s:.0f} q-20 -30 0 -60 M{x+140*s:.0f} {y-30*s:.0f} q-20 -30 0 -60" stroke="{steam}" stroke-width="{7*s:.0f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x:.0f} {y:.0f} h{200*s:.0f} v{90*s:.0f} a{100*s:.0f} {80*s:.0f} 0 0 1 {-200*s:.0f} 0Z" fill="{c}"/>'
            f'<ellipse cx="{x+100*s:.0f}" cy="{y:.0f}" rx="{100*s:.0f}" ry="{18*s:.0f}" fill="{coffee}"/>'
            f'<path d="M{x+200*s:.0f} {y+30*s:.0f} q{60*s:.0f} 0 {50*s:.0f} {50*s:.0f} q-8 30 {-56*s:.0f} {36*s:.0f}" stroke="{c}" stroke-width="{18*s:.0f}" fill="none"/>'
            f'<ellipse cx="{x+110*s:.0f}" cy="{y+184*s:.0f}" rx="{150*s:.0f}" ry="{20*s:.0f}" fill="{c}" opacity="0.6"/></g>')


def window(x, y, w, h, frame_c=M, sky=BL, star=G):
    stars = "".join(f'<circle cx="{x+w*fx:.0f}" cy="{y+h*fy:.0f}" r="{r}" fill="{star}"/>' for fx, fy, r in
                    [(.2, .2, 5), (.7, .15, 4), (.4, .35, 3), (.85, .4, 5), (.15, .55, 3), (.6, .5, 4), (.3, .12, 3)])
    moon = f'<circle cx="{x+w*0.72:.0f}" cy="{y+h*0.28:.0f}" r="{w*0.09:.0f}" fill="{M}"/><circle cx="{x+w*0.75:.0f}" cy="{y+h*0.26:.0f}" r="{w*0.08:.0f}" fill="{sky}"/>'
    return (f'<g><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w/2:.0f}" fill="{sky}"/>{stars}{moon}'
            f'<path d="M{x:.0f} {y+h:.0f} V{y+w/2:.0f} A{w/2:.0f} {w/2:.0f} 0 0 1 {x+w:.0f} {y+w/2:.0f} V{y+h:.0f}" fill="none" stroke="{frame_c}" stroke-width="22"/>'
            f'<rect x="{x+w/2-6:.0f}" y="{y:.0f}" width="12" height="{h:.0f}" fill="{frame_c}"/>'
            f'<rect x="{x:.0f}" y="{y+h*0.55:.0f}" width="{w:.0f}" height="12" fill="{frame_c}"/>'
            f'<rect x="{x-40:.0f}" y="{y+h:.0f}" width="{w+80:.0f}" height="28" rx="8" fill="{frame_c}"/></g>')


def plant(x, y, s=1.0, pot=GD, leaf=BL):
    return (f'<g><path d="M{x:.0f} {y:.0f} q{-80*s:.0f} {-60*s:.0f} {-60*s:.0f} {-170*s:.0f} q{50*s:.0f} {40*s:.0f} {60*s:.0f} {170*s:.0f}Z" fill="{leaf}"/>'
            f'<path d="M{x:.0f} {y:.0f} q{70*s:.0f} {-80*s:.0f} {40*s:.0f} {-190*s:.0f} q{-50*s:.0f} {60*s:.0f} {-40*s:.0f} {190*s:.0f}Z" fill="{leaf}"/>'
            f'<path d="M{x:.0f} {y:.0f} q{10*s:.0f} {-120*s:.0f} {0:.0f} {-230*s:.0f} q{-24*s:.0f} {110*s:.0f} {0:.0f} {230*s:.0f}Z" fill="{leaf}"/>'
            f'<path d="M{x-70*s:.0f} {y:.0f} h{140*s:.0f} l{-16*s:.0f} {110*s:.0f} h{-108*s:.0f}Z" fill="{pot}"/></g>')


def bars_mora(x, y, s=1.0):
    # comparación mora corta / mora larga (sin cifras)
    return (f'<g font-family="Inter" font-weight="600">'
            f'<text x="{x:.0f}" y="{y:.0f}" font-size="{30*s:.0f}" fill="{B}">Atraso corto</text>'
            f'<rect x="{x:.0f}" y="{y+20*s:.0f}" width="{220*s:.0f}" height="{44*s:.0f}" rx="{22*s:.0f}" fill="{R}"/>'
            f'<rect x="{x:.0f}" y="{y+76*s:.0f}" width="{300*s:.0f}" height="{44*s:.0f}" rx="{22*s:.0f}" fill="{B}" opacity="0.85"/>'
            f'<text x="{x:.0f}" y="{y+190*s:.0f}" font-size="{30*s:.0f}" fill="{B}">Atraso largo</text>'
            f'<rect x="{x:.0f}" y="{y+210*s:.0f}" width="{440*s:.0f}" height="{44*s:.0f}" rx="{22*s:.0f}" fill="{R}"/>'
            f'<rect x="{x:.0f}" y="{y+266*s:.0f}" width="{760*s:.0f}" height="{44*s:.0f}" rx="{22*s:.0f}" fill="{B}" opacity="0.85"/>'
            f'</g>')
