from art import *
from pieces import disp, sans, pill, root, block, accent, FEED, ch
from PIL import Image
import os

LIB = os.environ.get("ORDHO_CHARS", "/home/claude/chars/lib")
W, H = FEED
CX, CW = 96, 556   # columna de texto


def mic(mx, my, flag_bg, flag_fg, lean=1):
    """Micrófono de reportero en pedestal; (mx,my) = centro de la cabeza del micrófono."""
    bx = mx + 70 * lean
    return (f'<svg style="position:absolute;left:0;top:0;" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<line x1="{mx}" y1="{my+40}" x2="{bx}" y2="{H+10}" stroke="{T}" stroke-width="14" stroke-linecap="round"/>'
            f'<line x1="{mx}" y1="{my+40}" x2="{bx}" y2="{H+10}" stroke="#5a4d52" stroke-width="5" stroke-linecap="round"/>'
            f'<g transform="rotate({-14*lean} {mx} {my})">'
            f'<rect x="{mx-46}" y="{my+30}" width="92" height="58" rx="10" fill="{flag_bg}" stroke="{T}" stroke-width="4"/>'
            f'<text x="{mx}" y="{my+67}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" '
            f'letter-spacing="1.5" fill="{flag_fg}">ORDHO</text>'
            f'<rect x="{mx-9}" y="{my+12}" width="18" height="22" fill="{T}"/>'
            f'<ellipse cx="{mx}" cy="{my}" rx="34" ry="38" fill="#2b2326" stroke="{T}" stroke-width="4"/>'
            f'<path d="M{mx-30} {my-8} H{mx+30} M{mx-33} {my+6} H{mx+33} M{mx-14} {my-34} V{my+34} M{mx+14} {my-34} V{my+34}" '
            f'stroke="{G}" stroke-width="3" opacity="0.8"/>'
            f'<ellipse cx="{mx-12}" cy="{my-16}" rx="9" ry="12" fill="#ffffff" opacity="0.25"/>'
            f'</g></svg>')


def reporter(name, right, h, head_fx, flag_bg, flag_fg, top=None, side=-1):
    """Personaje grande, anclado a la derecha, con micrófono frente a la boca."""
    iw, ih = Image.open(f"{LIB}/{name}.png").size
    w = h * iw / ih
    x = right - w
    y = top if top is not None else H - h * 0.9
    hx = x + w * head_fx
    mx, my = hx + side * h * 0.11, y + h * 0.2
    return ch(name, round(x), round(y), h)


def table(rows, fg, num, line, size=34, nsize=46, bold_last=False):
    out = ""
    for i, (a, b) in enumerate(rows):
        last = bold_last and i == len(rows) - 1
        out += (f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:18px;padding:20px 0;'
                f'border-bottom:2px solid {line};">'
                f'<p style="{sans(size, fg, 800 if last else 500)}">{a}</p>'
                f'<p style="{sans(nsize + (4 if last else 0), num, 800)}white-space:nowrap;font-variant-numeric:tabular-nums;letter-spacing:-0.5px;">{b}</p></div>')
    return f'<div style="display:flex;flex-direction:column;">{out}</div>'


def live(c_bg, c_fg):
    return (f'<div style="display:inline-flex;align-items:center;gap:12px;background:{c_bg};border-radius:40px;'
            f'padding:10px 22px;width:max-content;"><div style="width:16px;height:16px;border-radius:8px;background:{c_fg};"></div>'
            f'<p style="{sans(28, c_fg, 800)}letter-spacing:3px;">ÚLTIMA HORA</p></div>')


def salario():
    s = []
    # 1 · Portada
    content = reporter("el-explica", 1040, 900, 0.5, G, B) + block(CX, 130, 600,
        live(G, B) +
        f'<h1 style="{disp(100, M)}">Así queda el salario mínimo en 2027</h1>'
        f'<p style="{sans(104, G, 800)}white-space:nowrap;letter-spacing:-2px;">$1.927.746</p>'
        f'<p style="{sans(42, M, 700)}">Sube 10,1 %</p>'
        f'<p style="{sans(32, M, 500)}max-width:500px;margin-top:40px;">Te lo explicamos en palabras simples. Guárdalo y envíaselo a quien gana el mínimo.</p>'
        f'<div style="margin-top:6px;">{pill("Desliza →", G, B, 32)}</div>', 24)
    s.append(root(W, H, B, frame(W, H, G), content, "Salario 2027 · Portada"))

    # 2 · Las cifras
    rows = [("Salario mínimo", "$1.927.746"), ("Auxilio de transporte", "$294.254"),
            ("Total al mes", "$2.222.000"), ("Valor del día", "$64.258")]
    content = reporter("ella-tecuento", 1060, 820, 0.5, B, M) + block(CX, 130, CW,
        f'<p style="{sans(34, GD, 700)}">Te cuento:</p>'
        f'<h2 style="{disp(86, B)}">así quedan las cifras</h2>'
        f'<div style="margin-top:20px;">{table(rows, T, B, MD)}</div>'
        f'<p style="{sans(30, T, 500)}margin-top:20px;">Rigen desde el 1 de enero de 2027. En 2026 eran $1.750.905 de salario y $249.095 de auxilio.</p>', 18)
    s.append(root(W, H, M, frame(W, H, B), content, "Salario 2027 · Cifras"))

    # 3 · Auxilio de transporte
    content = reporter("el-ojo", 1010, 860, 0.42, G, B) + block(CX, 140, 580,
        f'<p style="{sans(34, G, 700)}">Ojo con esto</p>'
        f'<h2 style="{disp(80, M)}">¿A quién le pagan el auxilio de transporte?</h2>'
        f'<div style="background:{BL};border-radius:28px;padding:32px 34px;margin-top:16px;">'
        f'<p style="{sans(38, M, 500)}">A quien gane <b style="color:{G}">hasta 2 salarios mínimos</b>: hasta <b style="white-space:nowrap">$3.855.492</b> al mes en 2027.</p></div>'
        f'<p style="{sans(34, M, 500)}margin-top:8px;max-width:520px;">No cuenta para los aportes a salud y pensión, pero sí para liquidar la prima y las cesantías.</p>', 22)
    s.append(root(W, H, B, frame(W, H, G), content, "Salario 2027 · Auxilio"))

    # 4 · Lo que llega a la cuenta
    rows = [("Salario", "$1.927.746"), ("− Salud (4 %)", "$77.110"), ("− Pensión (4 %)", "$77.110"),
            ("+ Auxilio de transporte", "$294.254"), ("Te llega al mes", "$2.067.780")]
    content = reporter("ella-brazos", 1050, 820, 0.5, B, M) + block(CX, 130, CW,
        f'<p style="{sans(34, GD, 700)}">Si ganas el mínimo</p>'
        f'<h2 style="{disp(84, B)}">esto es lo que llega a tu cuenta</h2>'
        f'<div style="margin-top:16px;">{table(rows, T, B, MD, size=32, bold_last=True)}</div>', 18)
    s.append(root(W, H, M, frame(W, H, B), content, "Salario 2027 · Neto"))

    # 5 · Horas extra y recargos
    rows = [("Hora ordinaria", "$9.180"), ("Hora nocturna (+35 %)", "$12.393"), ("Extra diurna (+25 %)", "$11.475"),
            ("Extra nocturna (+75 %)", "$16.065"), ("Dominical (+90 %)", "$17.442")]
    content = reporter("el-senala-b", 1050, 840, 0.72, G, B, top=700) + block(CX, 120, CW,
        f'<p style="{sans(34, G, 700)}">Valor de la hora</p>'
        f'<h2 style="{disp(78, M)}">Así quedan las horas extra y los recargos</h2>'
        f'<div style="margin-top:10px;">{table(rows, M, G, BL, size=32, nsize=44)}</div>'
        f'<p style="{sans(28, M, 500)}margin-top:16px;">Con jornada de 42 horas semanales. La noche empieza a las 7 p. m. Desde julio de 2027, el recargo de domingo o festivo sube al 100 %.</p>', 14)
    s.append(root(W, H, B, frame(W, H, G), content, "Salario 2027 · Horas"))

    # 6 · Si tienes empleados
    items = ["Salario y auxilio de transporte", "Aportes a seguridad social", "Caja de compensación",
             "Prima, cesantías, intereses y vacaciones"]
    rows_ = "".join(f'<div style="display:flex;gap:22px;align-items:center;background:#ffffff;border-radius:24px;padding:22px 28px;">'
                    f'<div style="flex:0 0 18px;height:18px;border-radius:9px;background:{GD};"></div>'
                    f'<p style="{sans(34, T, 500)}">{t}</p></div>' for t in items)
    content = reporter("ella-tecuento-b", 1040, 840, 0.42, B, M) + block(CX, 130, CW,
        f'<p style="{sans(34, GD, 700)}">Si tienes empleados</p>'
        f'<h2 style="{disp(74, B)}">Un mínimo te cuesta más que</h2><p style="{sans(76, B, 800)}letter-spacing:-1.5px;margin-top:-8px;">$1.927.746</p>'
        f'<div style="display:flex;flex-direction:column;gap:16px;margin-top:18px;">{rows_}</div>'
        f'<p style="{sans(32, T, 600)}margin-top:12px;">Haz las cuentas antes de la primera nómina de enero.</p>', 18)
    s.append(root(W, H, M, frame(W, H, B), content, "Salario 2027 · Empleador"))

    # 7 · Cierre (los dos, un micrófono entre ambos)
    content = (ch("el-hola", 300, 760, 700) + ch("ella-saluda", 560, 750, 720)
               + block(110, 140, 860,
        f'<h2 style="{disp(100, M)}">Guárdalo para la {accent("primera nómina", G)} de 2027</h2>'
        f'<p style="{sans(38, M)}">Y envíaselo a quien gana el mínimo o a quien paga una nómina.</p>'
        f'<p style="{sans(32, M, 500)}">¿Dudas con tu liquidación o con la de tus empleados? Escríbenos <b style="color:{G}">NÓMINA</b> por DM.</p>'
        f'<p style="{sans(26, M, 600)}opacity:0.8;">Información general · @ordho_abogados</p>', 22))
    s.append(root(W, H, B, frame(W, H, G), content, "Salario 2027 · Cierre"))
    return s
