from art import *
from pieces import disp, sans, pill, root, block, accent, FEED, ch
from viral import car, ticket, keys, door


def meme(top_lines, scene_bg, scene, caption_bold, caption, title, char=None):
    """Plantilla de meme con marca: arriba la situación, abajo la escena, cierre con el paso a seguir."""
    W, H = FEED
    art = frame(W, H, G)
    art += f'<rect x="70" y="440" width="940" height="620" rx="30" fill="{scene_bg}"/>'
    art += (f'<g transform="translate(40 150) scale(0.72)">{scene}</g>' if char else scene)
    lines = "".join(
        f'<p style="{sans(46, M, 700)}line-height:1.25;"><span style="color:{G}">{who}</span> {txt}</p>' for who, txt in top_lines)
    content = block(96, 110, 888, lines, 22)
    content += block(96, 1095, 888,
                     f'<p style="{disp(48, M, opsz=11)}">{caption_bold}</p>'
                     f'<p style="{sans(30, G, 700)}">{caption}</p>', 10)
    if char:
        content = ch(char, 730, 470, 580) + content
    return root(W, H, B, art, content, title)


def memes():
    out = []
    # 1 · Marca
    scene = (f'<g>'
             f'<rect x="150" y="520" width="300" height="300" rx="40" fill="{G}"/>'
             f'<text x="300" y="700" text-anchor="middle" font-family="Bodoni Moda" font-weight="600" font-size="120" fill="{B}" style="font-optical-sizing:none;font-variation-settings:\'opsz\' 11,\'wght\' 560">K</text>'
             f'<text x="300" y="870" text-anchor="middle" font-family="Inter" font-weight="700" font-size="30" fill="{M}">Logo ✓</text>'
             f'<rect x="490" y="560" width="160" height="220" rx="18" fill="{R}"/><rect x="510" y="600" width="120" height="70" rx="10" fill="{M}"/>'
             f'<text x="570" y="870" text-anchor="middle" font-family="Inter" font-weight="700" font-size="30" fill="{M}">Empaques ✓</text>'
             f'<rect x="700" y="520" width="200" height="300" rx="30" fill="{T}"/><rect x="714" y="534" width="172" height="272" rx="22" fill="{M}"/>'
             f'<circle cx="800" cy="640" r="40" fill="{G}"/>'
             f'<text x="800" y="870" text-anchor="middle" font-family="Inter" font-weight="700" font-size="30" fill="{M}">Redes ✓</text>'
             f'<rect x="250" y="920" width="580" height="100" rx="20" fill="none" stroke="{G}" stroke-width="5" stroke-dasharray="16 12"/>'
             f'<text x="540" y="985" text-anchor="middle" font-family="Inter" font-weight="800" font-size="36" fill="{G}">Registro de marca: ???</text></g>')
    out.append(meme([("Mi emprendimiento:", "logo, empaques, Instagram, clientes…"),
                     ("El registro de la marca:", "")],
                    BL, scene, "Tener todo listo no es lo mismo que tener la marca a tu nombre.",
                    "Escríbenos MARCA y revisamos si tu nombre está libre.", "Meme · Marca", "ella-marca"))

    # 2 · Arriendo (arrendador)
    days = ""
    for r in range(4):
        for c in range(7):
            x, y = 180 + c * 100, 560 + r * 100
            days += f'<rect x="{x}" y="{y}" width="80" height="80" rx="12" fill="{M}"/>'
            if r * 7 + c < 25:
                days += f'<path d="M{x+16} {y+16} l48 48 M{x+64} {y+16} l-48 48" stroke="{B}" stroke-width="8" stroke-linecap="round"/>'
    scene = (f'<g>{days}<rect x="180" y="490" width="680" height="50" rx="14" fill="{G}"/>'
             f'<text x="520" y="525" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" letter-spacing="4" fill="{B}">EL MES DEL ARRIENDO</text>'
             + hourglass(880, 760, 0.8, c=G, sand=M) + '</g>')
    out.append(meme([("El arrendatario:", "«Ya casi te pago.»"),
                     ("El calendario:", "")],
                    BL, scene, "Esperar sin hacer nada también tiene costo.",
                    "Escríbenos ARRIENDO y te decimos qué sí puedes hacer.", "Meme · Arriendo", "el-piensa-b"))

    # 3 · Centrales de riesgo
    scene = (f'<g>{folder(170, 640, 1.4, c=G, label="HISTORIAL", lc=B, paper=M)}'
             f'{magnifier(760, 650, 1.1, c=M)}'
             f'<g transform="rotate(-8 330 560)"><rect x="200" y="510" width="260" height="90" rx="18" fill="{M}"/>'
             f'<text x="330" y="570" text-anchor="middle" font-family="Bodoni Moda" font-weight="600" font-size="52" fill="{B}" style="font-optical-sizing:none;font-variation-settings:\'opsz\' 11,\'wght\' 560">$50.000</text></g></g>')
    out.append(meme([("Yo:", "«Es una deuda pequeñita, eso nadie la ve.»"),
                     ("Mi historial crediticio:", "")],
                    BL, scene, "Una deuda pequeña también puede quedar en tu historial.",
                    "Escríbenos REPORTE y revisamos tu caso contigo.", "Meme · Centrales", "el-aviso-b"))
    return out
