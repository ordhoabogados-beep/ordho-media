from art import *

FEED = (1080, 1350)
STORY = (1080, 1920)


def disp(size, color, extra="", opsz=None):
    o = opsz or (28 if size >= 100 else 11)
    return (f"font-family:'Bodoni Moda',serif;font-weight:500;font-optical-sizing:none;"
            f"font-variation-settings:'opsz' {o},'wght' 520;font-size:{size}px;line-height:1.04;"
            f"color:{color};margin:0;letter-spacing:-0.5px;{extra}")


def sans(size, color, weight=500, extra=""):
    return (f"font-family:Inter,sans-serif;font-weight:{weight};font-size:{size}px;line-height:1.32;"
            f"color:{color};margin:0;{extra}")


def pill(text, bg, fg, size=32, extra=""):
    return (f'<div style="display:inline-flex;align-items:center;gap:14px;padding:18px 34px;border-radius:999px;'
            f'background:{bg};{sans(size, fg, 700)}letter-spacing:0.5px;{extra}">{text}</div>')


def root(w, h, bg, art, content, title):
    return (f'<div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;background:{bg};">'
            f'{svg(w, h, art)}{content}</div>'), title


def block(x, y, w, inner, gap=28, extra=""):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;display:flex;flex-direction:column;'
            f'gap:{gap}px;{extra}">{inner}</div>')


def handle(color, w, h, bottom=78):
    return (f'<div style="position:absolute;left:0;width:{w}px;top:{h-bottom-34}px;text-align:center;'
            f'{sans(26, color, 600)}letter-spacing:3px;">@ORDHO_ABOGADOS</div>')


import os as _os
CHAR_BASE = _os.environ.get("ORDHO_CHARS", "/home/claude/chars/lib")


def ch(name, x, y, h):
    return (f'<img src="file://{CHAR_BASE}/{name}.png" alt="" '
            f'style="position:absolute;left:{x}px;top:{y}px;height:{h}px;">')


def accent(t, c):
    return f'<span style="color:{c}">{t}</span>'


# ---------------------------------------------------------------- CARRUSEL 05
def c05():
    W, H = FEED
    s = []
    # 1 · Portada borgoña
    art = frame(W, H, G) + confetti(W, H, 70, [G, M, R], seed=5, avoid=[(80, 120, 1000, 560), (80, 1120, 1000, 1240)])
    art += folder(560, 760, 1.25, c=BL, label="HISTORIAL", lc=M)
    art += f'<g><rect x="610" y="905" width="300" height="70" rx="35" fill="{M}"/><text x="760" y="952" text-anchor="middle" font-family="Inter" font-weight="800" font-size="34" letter-spacing="3" fill="{B}">¿EN MORA?</text></g>'
    art += receipt(150, 640, 1.08, stamp=True, rot=-8)
    art += hourglass(860, 560, 0.75, c=G, sand=M)
    content = block(96, 150, 888,
                    f'<h1 style="{disp(124, M)}">Ya pagaste…<br>¿y sigues {accent("reportado", G)}?</h1>', 0)
    content += (f'<div style="position:absolute;left:96px;right:96px;top:1150px;display:flex;justify-content:space-between;align-items:center;">'
                f'<p style="{sans(30, M, 600)}max-width:520px;">Guárdalo y envíaselo a quien siempre dice «yo ya pagué».</p>'
                f'{pill("Desliza →", G, B, 32)}</div>')
    s.append(root(W, H, B, art, content, "Carrusel 05 · Portada"))

    # 2 · Marfil: pagar no borra al instante
    art = frame(W, H, B) + confetti(W, 420, 14, [G, R], seed=8, avoid=[(60, 60, 1020, 420)])
    art += calendar(110, 760, 1.25, top=B, day="15", month="MARZO")
    art += f'<g transform="rotate(-12 260 720)"><rect x="150" y="690" width="230" height="74" rx="37" fill="{GD}"/><text x="265" y="738" text-anchor="middle" font-family="Inter" font-weight="800" font-size="32" letter-spacing="2" fill="{M}">PAGASTE</text></g>'
    art += folder(600, 860, 1.3, c=B, label="HISTORIAL", lc=M)
    art += f'<path d="M500 1000 h70 m-20 -18 l20 18 l-20 18" stroke="{GD}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    content = block(110, 140, 860,
                    f'<p style="{sans(34, GD, 700)}letter-spacing:1px;">Te cuento:</p>'
                    f'<h2 style="{disp(92, B)}">pagar no borra el reporte al instante.</h2>'
                    f'<p style="{sans(38, T)}">El día que pagas, tu deuda cambia de estado. Pero el registro de que hubo un atraso se queda un tiempo más en tu historial.</p>', 30)
    s.append(root(W, H, M, art, content, "Carrusel 05 · Pagar no borra al instante"))

    # 3 · Borgoña: lo que sí debe cambiar
    art = frame(W, H, G) + confetti(W, H, 26, [G, R], seed=11, avoid=[(60, 100, 1020, 1250)])
    art += receipt(800, 1010, 0.6, stamp=True, rot=10)
    items = [("Tu deuda debe aparecer como <b>pagada</b>, no como vencida."),
             ("El saldo debe quedar en cero, o en lo que de verdad debas."),
             ("La entidad debe <b>actualizar</b> esa información en las centrales.")]
    rows = ""
    for t in items:
        rows += (f'<div style="display:flex;gap:30px;align-items:flex-start;">'
                 f'<div style="flex:0 0 64px;height:64px;border-radius:32px;background:{G};display:flex;align-items:center;justify-content:center;">'
                 f'<svg aria-hidden="true" width="34" height="28" viewBox="0 0 34 28"><path d="M3 15 l9 9 l19 -21" stroke="{B}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
                 f'<p style="{sans(40, M, 500)}padding-top:6px;">{t}</p></div>')
    content = block(110, 150, 860, f'<h2 style="{disp(96, M)}">Lo que sí debe cambiar el día que pagas</h2>'
                    f'<div style="display:flex;flex-direction:column;gap:40px;width:640px;margin-top:20px;">{rows}</div>', 40)
    s.append(root(W, H, B, art, content, "Carrusel 05 · Lo que sí cambia"))

    # 4 · Marfil: ¿cuánto tiempo más? (con bloqueo)
    art = frame(W, H, B) + hourglass(800, 140, 0.9, c=GD, sand=B)
    art += bars_mora(110, 640, 0.95)
    art += f'<g font-family="Inter" font-weight="600" font-size="24" fill="{T}"><rect x="110" y="960" width="26" height="26" rx="6" fill="{R}"/><text x="148" y="981">Mora</text><rect x="260" y="960" width="26" height="26" rx="6" fill="{B}" opacity="0.85"/><text x="298" y="981">Tiempo del dato negativo</text></g>'
    art += f'<rect x="110" y="1040" width="860" height="210" rx="28" fill="{B}"/>'
    art += lock(150, 1065, 1.15, c=G)
    content = block(110, 150, 680, f'<h2 style="{disp(100, B)}">¿Cuánto tiempo más?</h2>'
                    f'<p style="{sans(38, T)}">Depende de cuánto duró el atraso. Mientras más larga la mora, más tiempo se queda el dato negativo.</p>', 26)
    content += block(310, 1080, 620, f'<p style="{disp(46, M)}">Hay un tope máximo y una forma exacta de contarlo.</p>'
                     f'<p style="{sans(30, G, 700)}">Te lo calculamos en la asesoría.</p>', 14)
    s.append(root(W, H, M, art, content, "Carrusel 05 · Cuánto tiempo más"))

    # 5 · Borgoña: esto no es normal
    art = frame(W, H, G) + magnifier(860, 1030, 0.85, c=G)
    flags = ["Pagaste y sigues apareciendo como deuda <b>vencida</b>.",
             "Te aparece un valor <b>distinto</b> al que pagaste.",
             "Ya pasó el tiempo y el dato negativo <b>sigue ahí</b>."]
    cards = ""
    for t in flags:
        cards += (f'<div style="display:flex;gap:28px;align-items:center;background:{BL};border-radius:28px;padding:34px 36px;">'
                  f'<svg aria-hidden="true" width="64" height="58" viewBox="0 0 64 58"><path d="M32 4 L60 54 H4Z" fill="{G}" stroke="{G}" stroke-width="6" stroke-linejoin="round"/><rect x="28.5" y="20" width="7" height="20" rx="3" fill="{B}"/><circle cx="32" cy="47" r="4" fill="{B}"/></svg>'
                  f'<p style="{sans(38, M, 500)}">{t}</p></div>')
    content = block(110, 150, 860, f'<p style="{sans(34, G, 700)}letter-spacing:1px;">Ojo con esto</p>'
                    f'<h2 style="{disp(100, M)}">Esto no es normal</h2>'
                    f'<div style="display:flex;flex-direction:column;gap:26px;margin-top:40px;">{cards}</div>', 18)
    s.append(root(W, H, B, art, content, "Carrusel 05 · Esto no es normal"))

    # 6 · Marfil: qué puedes hacer
    art = frame(W, H, B) + confetti(W, H, 16, [G, R], seed=21, avoid=[(60, 60, 1020, 1290)])
    art += document(720, 930, 0.55, title="PAZ Y SALVO", rot=8)
    steps = [("Guarda tu paz y salvo", "o el soporte del pago. Es tu mejor prueba."),
             ("Consulta tu historial", "en las centrales. Hacerlo es gratis."),
             ("Si algo no cuadra, reclama", "por escrito a la entidad que te reportó. Tiene un plazo para responderte.")]
    rows = ""
    for i, (a, b) in enumerate(steps, 1):
        rows += (f'<div style="display:flex;gap:30px;align-items:flex-start;">'
                 f'<div style="flex:0 0 76px;height:76px;border-radius:38px;background:{B};display:flex;align-items:center;justify-content:center;{disp(46, M, opsz=11)}">{i}</div>'
                 f'<div><p style="{sans(40, B, 700)}">{a}</p><p style="{sans(34, T, 500)}margin-top:6px;">{b}</p></div></div>')
    content = block(110, 150, 600, f'<h2 style="{disp(100, B)}">Qué puedes hacer tú</h2>'
                    f'<div style="display:flex;flex-direction:column;gap:46px;margin-top:24px;">{rows}</div>', 30)
    s.append(root(W, H, M, art, content, "Carrusel 05 · Qué puedes hacer"))

    # 7 · Marfil: caso ilustrativo
    scr = (f'<rect x="760" y="760" width="200" height="40" rx="10" fill="{B}"/>'
           f'<text x="860" y="787" text-anchor="middle" font-family="Inter" font-weight="700" font-size="20" fill="{M}">Tu crédito</text>'
           f'<rect x="760" y="830" width="200" height="120" rx="16" fill="{MD}"/>'
           f'<text x="860" y="882" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="{B}">Estado:</text>'
           f'<text x="860" y="920" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="{B}">«en mora»</text>'
           f'<rect x="760" y="980" width="200" height="14" rx="7" fill="{MD}"/><rect x="760" y="1010" width="150" height="14" rx="7" fill="{MD}"/>'
           f'<rect x="760" y="1150" width="200" height="56" rx="28" fill="{GD}"/>')
    art = frame(W, H, B) + phone(730, 700, 1.0, screen=M, body=B, content=scr)
    art += f'<g transform="rotate(-16 975 690)"><circle cx="975" cy="690" r="52" fill="{G}"/><text x="975" y="715" text-anchor="middle" font-family="Bodoni Moda" font-weight="600" font-size="72" fill="{B}">?</text></g>'
    content = block(110, 140, 600,
                    pill("Caso ilustrativo", B, M, 26, "align-self:flex-start;padding:12px 26px;")
                    + f'<h2 style="{disp(92, B)}">Julián ya había pagado</h2>'
                    + f'<p style="{sans(35, T)}">Pagó su tarjeta en marzo. En junio pidió un crédito y le dijeron que seguía «en mora».</p>'
                    + f'<p style="{sans(35, T)}">Revisamos su historial: la deuda seguía como vencida, no como pagada.</p>'
                    + f'<p style="{sans(35, T)}">Con su paz y salvo en la mano, presentó un reclamo para que corrigieran el dato.</p>', 28)
    s.append(root(W, H, M, art, content, "Carrusel 05 · Caso ilustrativo"))

    # 8 · Borgoña CTA dorado
    art = frame(W, H, G) + confetti(W, H, 60, [G, M, R], seed=31, avoid=[(80, 100, 1000, 1000), (80, 1200, 1000, 1290)])
    art += folder(150, 990, 1.0, c=G, label="REPORTE", lc=B, paper=M)
    content = ch("ella-despide", 700, 760, 450) + block(110, 170, 860, f'<h2 style="{disp(112, M)}">¿Pagaste y algo {accent("no cuadra", G)}?</h2>'
                    f'<p style="{sans(40, M)}">Escríbenos <b style="color:{G}">REPORTE</b> por DM. Revisamos tu historial contigo y te explicamos tus opciones en palabras simples.</p>'
                    + pill("Escribe REPORTE por DM", G, B, 36, "align-self:flex-start;margin-top:14px;"), 36)
    content += (f'<p style="position:absolute;left:0;width:{W}px;top:1235px;text-align:center;{sans(28, M, 600)}">'
                f'Guárdalo para cuando lo necesites · @ordho_abogados</p>')
    s.append(root(W, H, B, art, content, "Carrusel 05 · Llamado a la acción"))
    return s


# ---------------------------------------------------------------- HISTORIAS
def story_hook(bg, art, question, kicker, pill_txt, title, dark=True):
    W, H = STORY
    fg = M if dark else B
    pc_bg, pc_fg = (G, B) if dark else (B, M)
    k = f'<p style="{sans(36, G if dark else GD, 700)}letter-spacing:1px;">{kicker}</p>' if kicker else ""
    content = block(100, 330, 880, k + f'<h1 style="{disp(110, fg)}">{question}</h1>'
                    + pill(pill_txt, pc_bg, pc_fg, 34, "align-self:flex-start;margin-top:18px;"), 26)
    return root(W, H, bg, art, content, title)


def story_answer(bg, art, big, body_html, title, dark=False, save="Guárdalo para cuando lo necesites", top=330):
    W, H = STORY
    fg = M if dark else B
    tc = M if dark else T
    content = block(100, top, 880, f'<h1 style="{disp(120, fg)}">{big}</h1>' + body_html(tc), 32)
    content += f'<div style="position:absolute;left:100px;top:1540px;{sans(32, G if dark else GD, 700)}">{save}</div>'
    return root(W, H, bg, art, content, title)


def stories():
    W, H = STORY
    out = []
    p = lambda t, sz=42: (lambda c: f'<p style="{sans(sz, c)}">{t}</p>')

    # LUN 30 · Ruido (mito o realidad)
    art = frame(W, H, G) + lights(W, 120, 9) + confetti(W, H, 50, [G, R, M], seed=41, avoid=[(80, 300, 1000, 960)])
    art += speaker(400, 1060, 1.2)
    art += f'<g font-family="Inter" font-weight="800" fill="{G}"><text x="150" y="1180" font-size="70">♪</text><text x="860" y="1120" font-size="90">♫</text><text x="900" y="1400" font-size="60">♪</text></g>'
    out.append(story_hook(B, art, "«Antes de las 10 p. m. puedo poner la música a todo volumen.»", "¿Mito o realidad?", "La respuesta, en la siguiente →", "Lun 30 nov · Historia 1 · Ruido"))
    art = frame(W, H, B) + confetti(W, H, 18, [G, R], seed=42, avoid=[(60, 280, 1020, 1660)])
    art += speaker(760, 1180, 0.62, c=B, cone=BL, waves=GD)
    body = lambda c: (f'<p style="{sans(44, c, 600)}">No hay una hora en la que el ruido esté permitido.</p>'
                      f'<p style="{sans(40, c)}max-width:640px;">Si tu fiesta afecta el descanso de los vecinos, la Policía puede pedirte que le bajes y, si no lo haces, apagar el equipo y ponerte una multa. A cualquier hora.</p>'
                      f'<p style="{sans(40, c)}max-width:640px;">Y el conjunto puede sancionarte aparte, si su reglamento lo dice.</p>')
    out.append(story_answer(M, art, "Mito.", body, "Lun 30 nov · Historia 2 · Ruido"))

    # MAR 1 · Mascotas en el ascensor
    art = frame(W, H, G) + elevator(360, 1080, 1.0, frame_c=G, door=BL)
    art += dog(60, 1380, 1.45, c=M, ear=MD, collar=G)
    art += "".join(paw(x, y, 0.9, c=BL, rot=r) for x, y, r in [(900, 1700, 10), (980, 1600, -10)])
    art += f'<text x="880" y="1060" font-family="Bodoni Moda" font-weight="600" font-size="200" fill="{G}">?</text>'
    out.append(story_hook(B, art, "¿El conjunto puede prohibir que tu perro use el ascensor?", "", "La respuesta, en la siguiente →", "Mar 1 dic · Historia 1 · Mascotas"))
    art = frame(W, H, B) + "".join(paw(x, y, 1.1, c=R, rot=r) for x, y, r in [(820, 1180, 15), (900, 1320, -5), (800, 1450, 20)])
    body = lambda c: (f'<p style="{sans(40, c)}max-width:700px;">La administración puede poner reglas de convivencia: correa, recoger lo que deja tu mascota y bozal si la raza lo exige.</p>'
                      f'<p style="{sans(44, c, 600)}max-width:700px;">Lo que no puede es prohibir que tu mascota pase por las zonas comunes, como el ascensor.</p>')
    out.append(story_answer(M, art, "No.", body, "Mar 1 dic · Historia 2 · Mascotas", save="Guárdalo para la próxima asamblea"))

    # MIÉ 2 · Precio estante vs caja
    art = frame(W, H, G) + shelf(110, 1300, 860) + shelf(110, 1720, 860)
    art += price_tag(130, 1360, 1.05, txt="$49.900") + price_tag(570, 1490, 1.0, c=G, txt="$59.900", tc=B, rot=7)
    art += confetti(W, 300, 14, [G, R], seed=51)
    out.append(story_hook(B, art, "En el estante decía $49.900. En la caja, $59.900. ¿Cuál pagas?", "", "La respuesta, en la siguiente →", "Mié 2 dic · Historia 1 · Precio"))
    art = frame(W, H, B) + price_tag(560, 1220, 1.05, c=B, txt="$49.900", tc=M, hole=M, rot=-10)
    art += phone(150, 1150, 0.7, screen=MD, body=B, content=f'<rect x="185" y="1230" width="112" height="112" rx="20" fill="{GD}"/><circle cx="241" cy="1286" r="34" fill="{M}"/><circle cx="241" cy="1286" r="18" fill="{GD}"/>')
    body = lambda c: (f'<p style="{sans(40, c)}">Solo estás obligado a pagar el precio que te anunciaron. Y si ves dos precios distintos, pagas el más bajo.</p>'
                      f'<p style="{sans(40, c, 600)}">Tip: tómale foto a la etiqueta antes de ir a la caja.</p>')
    out.append(story_answer(M, art, "El anunciado.", body, "Mié 2 dic · Historia 2 · Precio", save="Guárdalo para tus compras de diciembre"))

    # JUE 3 · Invitación al Carrusel 05 (sin respuesta)
    art = frame(W, H, G) + confetti(W, H, 60, [G, M, R], seed=61, avoid=[(80, 300, 1000, 1000)])
    art += receipt(170, 1020, 1.45, stamp=True, rot=-7) + hourglass(760, 1140, 1.0)
    out.append(story_hook(B, art, "Ya pagaste… ¿y sigues reportado?", "Nuevo en el perfil", "Míralo en nuestro carrusel de hoy →", "Jue 3 dic · Historia 1 · Carrusel 05"))
    art = frame(W, H, B) + folder(300, 1150, 1.5, c=B, label="HISTORIAL", lc=M) + magnifier(800, 1060, 0.9, c=GD)
    body = lambda c: f'<p style="{sans(42, c)}max-width:760px;">Te contamos qué debe cambiar el día que pagas y qué no es normal. Está en el carrusel de hoy.</p>'
    out.append(story_answer(M, art, "Pasa más de lo que crees.", body, "Jue 3 dic · Historia 2 · Carrusel 05", save="Ve al perfil y guárdalo"))

    # VIE 4 · Trabajar el 8 de diciembre
    art = frame(W, H, G) + calendar(330, 1080, 1.4, top=G, day="8", month="DIC", paper=M, txt=B)
    art += "".join(candle(x, y, 0.95) for x, y in [(170, 1480), (250, 1530), (860, 1460), (940, 1520)])
    art += confetti(W, 320, 12, [G, R], seed=71)
    out.append(story_hook(B, art, "¿Te toca trabajar el 8 de diciembre?", "", "Lo que te deben pagar, en la siguiente →", "Vie 4 dic · Historia 1 · Festivo"))
    art = frame(W, H, B) + calendar(650, 1190, 0.95, top=B, day="8", month="DIC") + candle(560, 1430, 0.8, c=B, flame=GD)
    body = lambda c: (f'<p style="{sans(40, c)}max-width:760px;">El 8 de diciembre es festivo. Si trabajas ese día, cada hora se paga con un <b>recargo del 90 %</b> sobre su valor ordinario.</p>'
                      f'<p style="{sans(36, c)}max-width:520px;">Ese recargo sube al 100 % en julio de 2027. Revisa tu desprendible de pago.</p>')
    out.append(story_answer(M, art, "Es festivo.", body, "Vie 4 dic · Historia 2 · Festivo", save="Envíaselo a quien trabaja ese día"))

    # SÁB 5 · Pagaré en blanco
    art = frame(W, H, G) + document(260, 1060, 1.1, title="PAGARÉ", rot=-5) + pen(880, 1460, 1.2, rot=30, c=M, tip=G)
    art += confetti(W, 320, 12, [G, R], seed=81)
    out.append(story_hook(B, art, "Te prestan plata y te piden firmar un pagaré en blanco. ¿Firmas?", "", "Lo que debes pedir, en la siguiente →", "Sáb 5 dic · Historia 1 · Pagaré"))
    art = frame(W, H, B) + document(560, 1180, 0.8, title="INSTRUCCIONES", rot=6)
    body = lambda c: (f'<p style="{sans(40, c)}">Es el documento que dice cómo y cuándo se pueden llenar los espacios en blanco: valor, fecha e intereses.</p>'
                      f'<p style="{sans(40, c, 600)}max-width:460px;">Léela, quédate con una copia y nunca firmes en blanco sin ella.</p>')
    out.append(story_answer(M, art, "Antes, pide la carta de instrucciones.", body, "Sáb 5 dic · Historia 2 · Pagaré", save="Guárdalo para cuando te pidan firmar"))

    # DOM 6 · Suave
    art = frame(W, H, G) + window(300, 1000, 480, 640, frame_c=M, sky=BL) + lights(W, 820, 8, sag=40) + cup(120, 1600, 1.0) + plant(900, 1720, 1.0, leaf=G, pot=M)
    W_, H_ = STORY
    content = block(100, 330, 880, f'<p style="{sans(36, G, 700)}">Feliz domingo</p><h1 style="{disp(120, M)}">Diciembre empezó. Vamos despacio.</h1>', 26)
    out.append(root(W_, H_, B, art, content, "Dom 6 dic · Historia 1 · Suave"))
    art = frame(W, H, B) + folder(620, 1360, 1.0, c=B, label="DICIEMBRE", lc=M) + confetti(W, H, 14, [G, R], seed=91, avoid=[(60, 280, 1020, 1660)])
    lst = ["Guarda las facturas de los regalos: sirven para la garantía.", "Revisa qué contratos vencen el 31 de diciembre.", "Deja tus papeles importantes en una sola carpeta."]
    rows = "".join(f'<div style="display:flex;gap:26px;align-items:flex-start;"><div style="flex:0 0 56px;height:56px;border-radius:28px;background:{GD};"></div><p style="{sans(40, T)}">{t}</p></div>' for t in lst)
    content = block(100, 330, 880, f'<h1 style="{disp(104, B)}">Antes de las fiestas</h1><div style="display:flex;flex-direction:column;gap:38px;margin-top:20px;max-width:820px;">{rows}</div>', 30)
    content += f'<div style="position:absolute;left:100px;top:1540px;{sans(32, GD, 700)}">Guárdalo y táchalo cuando lo hagas</div>'
    out.append(root(W_, H_, M, art, content, "Dom 6 dic · Historia 2 · Suave"))
    return out
