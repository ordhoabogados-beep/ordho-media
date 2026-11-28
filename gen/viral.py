from art import *
from pieces import disp, sans, pill, root, block, accent, FEED, ch


def car(x, y, s=1.0, c=G, win=M):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M20 120 q0 -30 30 -36 l50 -10 l40 -44 q12 -12 30 -12 h120 q20 0 32 14 l40 44 l40 8 q30 6 30 36 v40 q0 12 -12 12 h-388 q-12 0 -12 -12z" fill="{c}"/>'
            f'<path d="M150 74 l30 -34 q6 -6 14 -6 h60 v40z M270 74 v-40 h44 q8 0 14 6 l30 34z" fill="{win}" opacity="0.9"/>'
            f'<circle cx="110" cy="172" r="36" fill="{T}"/><circle cx="110" cy="172" r="14" fill="{MD}"/>'
            f'<circle cx="330" cy="172" r="36" fill="{T}"/><circle cx="330" cy="172" r="14" fill="{MD}"/>'
            f'<rect x="392" y="104" width="22" height="14" rx="4" fill="{M}"/></g>')


def ticket(x, y, s=1.0, rot=8, text="NO RESPONDEMOS"):
    w, h = 300 * s, 190 * s
    return (f'<g transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})"><rect x="{x+10:.0f}" y="{y+12:.0f}" width="{w:.0f}" height="{h:.0f}" rx="12" fill="{BD}" opacity="0.3"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="12" fill="{M}"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{52*s:.0f}" rx="12" fill="{B}"/>'
            f'<text x="{x+w/2:.0f}" y="{y+36*s:.0f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{24*s:.0f}" letter-spacing="2" fill="{M}">PARQUEADERO</text>'
            f'<text x="{x+w/2:.0f}" y="{y+108*s:.0f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{25*s:.0f}" fill="{B}">{text}</text>'
            f'<text x="{x+w/2:.0f}" y="{y+142*s:.0f}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="{20*s:.0f}" fill="{B}">POR DAÑOS NI ROBOS</text></g>')


def bill(x, y, s=1.0, rot=0, c=R):
    w, h = 260 * s, 130 * s
    return (f'<g transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="10" fill="{c}" stroke="{B}" stroke-width="3"/>'
            f'<circle cx="{x+w/2:.0f}" cy="{y+h/2:.0f}" r="{36*s:.0f}" fill="none" stroke="{B}" stroke-width="3"/>'
            f'<text x="{x+w/2:.0f}" y="{y+h/2+14*s:.0f}" text-anchor="middle" font-family="Bodoni Moda" font-weight="600" font-size="{42*s:.0f}" fill="{B}" style="font-optical-sizing:none;font-variation-settings:\'opsz\' 11,\'wght\' 560">$</text></g>')


def keys(x, y, s=1.0, c=G):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="40" cy="40" r="36" fill="none" stroke="{c}" stroke-width="12"/>'
            f'<rect x="70" y="32" width="150" height="16" rx="8" fill="{c}"/><rect x="180" y="40" width="14" height="36" rx="5" fill="{c}"/><rect x="204" y="40" width="14" height="26" rx="5" fill="{c}"/>'
            f'<circle cx="60" cy="95" r="26" fill="none" stroke="{c}" stroke-width="10" transform="rotate(30 60 95)"/></g>')


def door(x, y, s=1.0, c=BL, frame_c=G):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="0" width="300" height="480" rx="10" fill="{frame_c}"/>'
            f'<rect x="22" y="22" width="256" height="458" fill="{c}"/>'
            f'<rect x="50" y="60" width="200" height="150" rx="8" fill="none" stroke="{frame_c}" stroke-width="5"/>'
            f'<rect x="50" y="250" width="200" height="190" rx="8" fill="none" stroke="{frame_c}" stroke-width="5"/>'
            f'<circle cx="240" cy="240" r="14" fill="{M}"/><rect x="226" y="262" width="28" height="40" rx="6" fill="{T}" opacity="0.6"/></g>')


def receipt_tip(x, y, s=1.0, rot=-6):
    w, h = 320 * s, 460 * s
    rows = "".join(f'<rect x="{x+34*s:.0f}" y="{y+(120+i*44)*s:.0f}" width="{(150 - (i%2)*40)*s:.0f}" height="{11*s:.0f}" rx="5" fill="{MD}"/>'
                   f'<rect x="{x+230*s:.0f}" y="{y+(120+i*44)*s:.0f}" width="{56*s:.0f}" height="{11*s:.0f}" rx="5" fill="{MD}"/>' for i in range(4))
    return (f'<g transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})"><rect x="{x+14:.0f}" y="{y+16:.0f}" width="{w:.0f}" height="{h:.0f}" rx="8" fill="{BD}" opacity="0.35"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="8" fill="{M}"/>'
            f'<text x="{x+w/2:.0f}" y="{y+70*s:.0f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{30*s:.0f}" letter-spacing="3" fill="{B}">CUENTA</text>{rows}'
            f'<rect x="{x+24*s:.0f}" y="{y+310*s:.0f}" width="{w-48*s:.0f}" height="{60*s:.0f}" rx="{10*s:.0f}" fill="{G}"/>'
            f'<text x="{x+40*s:.0f}" y="{y+350*s:.0f}" font-family="Inter" font-weight="800" font-size="{26*s:.0f}" fill="{B}">Propina incluida</text>'
            f'<rect x="{x+34*s:.0f}" y="{y+400*s:.0f}" width="{252*s:.0f}" height="{4*s:.0f}" fill="{B}"/></g>')


def frase_slide(n, frase, verdad, extra, bg, art_scene, title, char=None):
    W, H = FEED
    dark = bg == B
    fg, tc, gold = (M, M, G) if dark else (B, T, GD)
    art = frame(W, H, gold) + art_scene
    bubble_bg = BL if dark else MD
    content = block(110, 120, 860,
                    f'<div style="display:flex;align-items:center;gap:20px;"><div style="width:84px;height:84px;border-radius:42px;background:{gold};display:flex;align-items:center;justify-content:center;{disp(52, B if dark else M, opsz=11)}">{n}</div>'
                    f'<p style="{sans(32, gold, 700)}letter-spacing:1px;">Te dicen:</p></div>'
                    f'<div style="position:relative;background:{bubble_bg};border-radius:36px;padding:40px 44px;">'
                    f'<p style="{disp(64, fg, opsz=11)}">«{frase}»</p>'
                    f'<div style="position:absolute;right:-18px;top:-30px;transform:rotate(8deg);border:5px solid {gold};border-radius:14px;padding:6px 18px;background:{bg};{sans(30, gold, 800)}letter-spacing:3px;">NO ES ASÍ</div></div>'
                    f'<p style="{sans(34, gold, 700)}letter-spacing:1px;margin-top:10px;">La verdad:</p>'
                    f'<p style="{sans(42, tc, 600)}max-width:600px;">{verdad}</p>'
                    + (f'<p style="{sans(32, tc, 500)}max-width:560px;opacity:0.9;">{extra}</p>' if extra else ""), 26)
    if char:
        content = ch(*char) + content
    return root(W, H, bg, art, content, title)


def viral():
    W, H = FEED
    s = []
    # Portada
    art = frame(W, H, G) + confetti(W, H, 80, [G, M, R], seed=101, avoid=[(80, 110, 1000, 640), (80, 1130, 1000, 1250)])
    art += receipt_tip(100, 700, 0.85, rot=-10) + ticket(380, 820, 0.95, rot=6)
    art += f'<g transform="rotate(-8 520 720)"><rect x="400" y="670" width="250" height="104" rx="18" fill="none" stroke="{G}" stroke-width="8"/><text x="525" y="742" text-anchor="middle" font-family="Inter" font-weight="800" font-size="44" letter-spacing="4" fill="{G}">FALSO</text></g>'
    content = ch("el-ojo", 760, 560, 590) + block(96, 140, 888, f'<h1 style="{disp(112, M)}">4 frases que te dicen como si fueran ley… {accent("y no lo son", G)}</h1>', 0)
    content += (f'<div style="position:absolute;left:96px;right:96px;top:1150px;display:flex;justify-content:space-between;align-items:center;">'
                f'<p style="{sans(30, M, 600)}max-width:540px;">¿Cuántas te han dicho a ti?</p>'
                f'{pill("Desliza →", G, B, 32)}</div>')
    s.append(root(W, H, B, art, content, "Viral · Portada"))

    s.append(frase_slide(1, "La propina ya viene incluida.",
                         "La propina es voluntaria. Antes de facturar te tienen que preguntar si la quieres incluir y cuánto.",
                         "Si te la cobraron sin preguntar, puedes pedir que la quiten de la cuenta.",
                         M, receipt_tip(560, 1010, 0.5, rot=-8), "Viral · 1 Propina", ("el-seguro", 780, 640, 600)))
    s.append(frase_slide(2, "No respondemos por daños ni robos.",
                         "Ese letrero no le quita al parqueadero el deber de cuidar tu vehículo mientras está a su cargo.",
                         "Guarda el tiquete: ahí consta que lo dejaste y en qué estado.",
                         B, car(470, 1100, 0.62), "Viral · 2 Parqueadero", ("ella-tecuento", 760, 640, 600)))
    s.append(frase_slide(3, "Para arrendarte, déjame un depósito.",
                         "En arriendos de vivienda no te pueden exigir un depósito en dinero como garantía.",
                         "Lo único que pueden pedir aparte es una garantía para los servicios públicos.",
                         M, bill(470, 1080, 0.75, rot=-12) + bill(520, 1150, 0.75, rot=6, c=G), "Viral · 3 Depósito", ("ella-llaves", 790, 640, 600)))
    s.append(frase_slide(4, "Es mi apartamento, entro cuando quiera.",
                         "Si lo arrendaste, para entrar necesitas el permiso de quien vive ahí, salvo una emergencia real.",
                         "",
                         B, door(560, 900, 0.62), "Viral · 4 Entrar sin permiso", ("el-firme", 800, 640, 600)))

    # Resumen para guardar
    art = frame(W, H, B) + confetti(W, H, 18, [G, R], seed=111, avoid=[(60, 60, 1020, 1290)])
    items = [("La propina", "es voluntaria y te deben preguntar."),
             ("El letrero del parqueadero", "no lo libra de cuidar tu carro."),
             ("En vivienda", "no te pueden exigir depósito en dinero."),
             ("El dueño", "no entra sin tu permiso, salvo emergencia.")]
    rows = "".join(f'<div style="display:flex;gap:28px;align-items:center;background:#ffffff;border-radius:26px;padding:28px 32px;">'
                   f'<div style="flex:0 0 72px;height:72px;border-radius:36px;background:{B};display:flex;align-items:center;justify-content:center;{disp(42, M, opsz=11)}">{i}</div>'
                   f'<p style="{sans(36, T, 500)}"><b style="color:{B}">{a}</b> {b}</p></div>' for i, (a, b) in enumerate(items, 1))
    content = block(110, 130, 860, f'<p style="{sans(32, GD, 700)}letter-spacing:1px;">Para tenerlo a mano</p>'
                    f'<h2 style="{disp(92, B)}">Guárdalo y que no te lo vuelvan a decir</h2>'
                    f'<div style="display:flex;flex-direction:column;gap:22px;margin-top:20px;">{rows}</div>', 18)
    s.append(root(W, H, M, art, content, "Viral · Resumen"))

    # CTA
    art = frame(W, H, G) + confetti(W, H, 60, [G, M, R], seed=121, avoid=[(80, 100, 1000, 900), (80, 1190, 1000, 1290)]) 
    content = ch("el-hola", 560, 880, 340) + ch("ella-saluda", 790, 870, 350) + block(110, 170, 860, f'<h2 style="{disp(108, M)}">¿Cuál de estas {accent("te han dicho", G)} a ti?</h2>'
                    f'<p style="{sans(40, M)}">Comenta el número. Y envíaselo a quien está por arrendar o siempre deja el carro en parqueadero.</p>'
                    f'<div style="display:flex;gap:18px;margin-top:20px;">' + "".join(
                        f'<div style="width:110px;height:110px;border-radius:55px;border:4px solid {G};display:flex;align-items:center;justify-content:center;{disp(60, G, opsz=11)}">{i}</div>' for i in range(1, 5))
                    + '</div>'
                    + f'<p style="{sans(34, M, 500)}margin-top:20px;">¿Te pasó con tu arriendo? Escríbenos <b style="color:{G}">ARRIENDO</b> por DM y lo revisamos contigo.</p>', 30)
    content += (f'<p style="position:absolute;left:0;width:{W}px;top:1235px;text-align:center;{sans(28, M, 600)}">'
                f'Información general · @ordho_abogados</p>')
    s.append(root(W, H, B, art, content, "Viral · Llamado a la acción"))
    return s
