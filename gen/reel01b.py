import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from reel2 import make_reel, W, H
from art import *
from viral import receipt_tip


def bg():
    a = f'<rect width="{W}" height="{H}" fill="{B}"/>' + frame(W, H, G)
    a += lights(W, 140, 9, sag=50)
    a += confetti(W, H, 40, [G, R, M], seed=9, avoid=[(60, 220, 1020, 1300)])
    a += f'<rect x="0" y="1420" width="{W}" height="500" fill="{BD}"/><rect x="0" y="1410" width="{W}" height="20" fill="{GD}"/>'
    a += cup(430, 1300, 0.7)
    return a


def stamp(txt, w=520):
    return (f'<g transform="rotate(-8 {w/2} 90)"><rect x="20" y="30" width="{w-40}" height="120" rx="22" fill="{B}" stroke="{G}" stroke-width="10"/>'
            f'<text x="{w/2}" y="112" text-anchor="middle" font-family="Inter" font-weight="800" font-size="60" letter-spacing="6" fill="{G}">{txt}</text></g>')


def card_si_no():
    return (f'<rect x="10" y="10" width="600" height="300" rx="36" fill="{M}"/>'
            f'<text x="310" y="110" text-anchor="middle" font-family="Inter" font-weight="800" font-size="50" fill="{B}">¿Incluimos la propina?</text>'
            f'<rect x="60" y="160" width="230" height="110" rx="55" fill="{G}"/><text x="175" y="235" text-anchor="middle" font-family="Inter" font-weight="800" font-size="56" fill="{B}">SÍ</text>'
            f'<rect x="330" y="160" width="230" height="110" rx="55" fill="{B}"/><text x="445" y="235" text-anchor="middle" font-family="Inter" font-weight="800" font-size="56" fill="{M}">NO</text>')


def receipt_x():
    return (receipt_tip(30, 20, 0.9, rot=-6)
            + f'<path d="M60 300 L300 380 M300 300 L60 380" stroke="{G}" stroke-width="22" stroke-linecap="round"/>')


def save_send():
    return (f'<circle cx="150" cy="150" r="130" fill="{G}"/><path d="M110 85 h80 v140 l-40 -30 l-40 30z" fill="{B}"/>'
            f'<circle cx="430" cy="150" r="130" fill="{M}"/><path d="M360 155 L500 90 L455 225 L430 170 Z" fill="{B}"/>')


lines = [
    {"id": "01", "who": "el", "pose": "el-aviso-b", "text": "Oye… ¿me cobraron la propina sin preguntarme?",
     "prop": {"name": "cuenta", "x": 800, "y": 660, "at": 0.3}},
    {"id": "02", "who": "ella", "pose": "ella-tecuento", "text": "Te cuento: la propina es voluntaria.",
     "prop": {"name": "voluntaria", "x": 330, "y": 640, "at": 0.9}},
    {"id": "03", "who": "el", "pose": "el-piensa-b", "text": "¿O sea que no estoy obligado a pagarla?"},
    {"id": "04", "who": "ella", "pose": "ella-mira", "text": "No. Antes de facturar te tienen que preguntar si la quieres incluir, y cuánto.",
     "prop": {"name": "sino", "x": 540, "y": 520, "at": 1.2}},
    {"id": "05", "who": "el", "pose": "el-seguro", "text": "¿Y si ya me la cobraron?"},
    {"id": "06", "who": "ella", "pose": "ella-brazos", "text": "Pides que la quiten de la cuenta. Así de simple.",
     "prop": {"name": "cuentax", "x": 330, "y": 650, "at": 0.4}},
    {"id": "07", "who": "el", "pose": "el-hola", "text": "¡Guárdalo y envíaselo a quien siempre paga sin mirar la cuenta!",
     "prop": {"name": "guardar", "x": 700, "y": 640, "at": 0.2}},
]
spec = {
    "bg_svg": bg(),
    "props": {"cuenta": {"svg": receipt_tip(30, 20, 0.9, rot=-6), "w": 360, "h": 480},
              "voluntaria": {"svg": stamp("VOLUNTARIA"), "w": 520, "h": 190},
              "sino": {"svg": card_si_no(), "w": 620, "h": 320},
              "cuentax": {"svg": receipt_x(), "w": 360, "h": 480},
              "guardar": {"svg": save_send(), "w": 580, "h": 300}},
    "title_lines": ["¿Te cobraron", "la propina sin", "preguntarte?"],
    "header": "¿Propina sin preguntarte?",
    "lines": lines,
    "idle": {"el": "el-cafe-b", "ella": "ella-serena"},
    "listen": {"el": "el-firme", "ella": "ella-serena"},
    "end_pose": {"el": "el-saluda", "ella": "ella-saluda"},
    "end_line": "y envíaselo a quien paga sin mirar",
    "char_h": 1250, "el_x": -30, "ella_x": 560, "feet_off": 170, "cap_y": 1180, "zoom": 1.3,
}
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        spec["preview"] = [0.4, 1.2, 2.6, 7.0, 12.0, 19.5, 24.0]
    total = make_reel(spec, sys.argv[2] if len(sys.argv) > 2 else "/home/claude/ordho-media/tts/out/guion-reel01b",
                      "/home/claude/ordho/reel01b-propina.mp4", "/home/claude/ordho/work_reel01b")
    print("duración", round(total, 1))
