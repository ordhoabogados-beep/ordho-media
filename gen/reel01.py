import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from reel import make_reel, W, H
from art import *
from viral import receipt_tip


def bg_restaurante():
    a = f'<rect width="{W}" height="{H}" fill="{B}"/>' + frame(W, H, G)
    a += lights(W, 150, 9, sag=50)
    a += confetti(W, H, 30, [G, R], seed=7, avoid=[(60, 250, 1020, 1900)])
    # mesa y cuenta al fondo
    a += f'<rect x="0" y="1340" width="{W}" height="580" fill="{BD}"/>'
    a += f'<rect x="0" y="1330" width="{W}" height="22" fill="{GD}"/>'
    a += receipt_tip(400, 1120, 0.62, rot=-6)
    a += cup(760, 1250, 0.6)
    return a


lines = [
    {"id": "01", "who": "el", "pose": "el-aviso-b", "text": "Oye… ¿me cobraron la propina sin preguntarme?"},
    {"id": "02", "who": "ella", "pose": "ella-tecuento", "text": "Te cuento: la propina es voluntaria."},
    {"id": "03", "who": "el", "pose": "el-piensa-b", "text": "¿O sea que no estoy obligado a pagarla?"},
    {"id": "04", "who": "ella", "pose": "ella-mira", "text": "No. Antes de facturar te tienen que preguntar si la quieres incluir, y cuánto."},
    {"id": "05", "who": "el", "pose": "el-seguro", "text": "¿Y si ya me la cobraron?"},
    {"id": "06", "who": "ella", "pose": "ella-brazos", "text": "Pides que la quiten de la cuenta. Así de simple."},
    {"id": "07", "who": "el", "pose": "el-hola", "text": "¡Guárdalo y envíaselo a quien siempre paga sin mirar la cuenta!"},
]
spec = {
    "bg_svg": bg_restaurante(),
    "title": "¿Te cobraron la propina sin preguntarte?",
    "lines": lines,
    "idle": {"el": "el-cafe-b", "ella": "ella-serena"},
    "listen": {"el": "el-firme", "ella": "ella-serena"},
    "end_pose": {"el": "el-saluda", "ella": "ella-saluda"},
    "end_title": "Guárdalo",
    "end_lines": ["y envíaselo a quien lo necesita", "@ordho_abogados"],
    "char_h": 940, "el_x": 40, "ella_x": 590, "cap_y": 700,
}
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        spec["preview"] = [1.0, 6.5, 12.0, 30.0]
    total = make_reel(spec, "/home/claude/ordho-media/tts/out/guion-reel01", "/home/claude/ordho/reel01-propina.mp4", "/home/claude/ordho/work_reel01")
    print("duración", round(total, 1))
