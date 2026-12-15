from art import *
from pieces import disp, sans, pill, root, block, accent, FEED, ch


def table(rows, fg, num, line, size=40, nsize=50, bold_last=False):
    out = ""
    for i, (a, b) in enumerate(rows):
        last = bold_last and i == len(rows) - 1
        out += (f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:22px 0;'
                f'border-bottom:2px solid {line};">'
                f'<p style="{sans(size, fg, 800 if last else 500)}">{a}</p>'
                f'<p style="{disp(nsize + (6 if last else 0), num, opsz=11)}white-space:nowrap;">{b}</p></div>')
    return f'<div style="display:flex;flex-direction:column;">{out}</div>'


def salario():
    W, H = FEED
    s = []
    # 1 · Portada
    art = frame(W, H, G) + confetti(W, H, 70, [G, M, R], seed=201, avoid=[(80, 120, 1000, 900), (80, 1130, 1000, 1250)])
    content = ch("el-senala", 720, 560, 600) + block(96, 140, 640,
        f'<p style="{sans(34, G, 700)}letter-spacing:3px;">YA HAY CIFRA</p>'
        f'<h1 style="{disp(104, M)}">Así queda el salario mínimo en 2027</h1>'
        f'<p style="{disp(118, G)}white-space:nowrap;">$1.927.746</p>'
        f'<p style="{sans(42, M, 700)}">Sube 10,1 %</p>', 22)
    content += (f'<div style="position:absolute;left:96px;right:96px;top:1150px;display:flex;justify-content:space-between;align-items:center;">'
                f'<p style="{sans(30, M, 600)}max-width:540px;">Guárdalo y envíaselo a quien gana el mínimo.</p>'
                f'{pill("Desliza →", G, B, 32)}</div>')
    s.append(root(W, H, B, art, content, "Salario 2027 · Portada"))

    # 2 · Las cifras
    art = frame(W, H, B)
    rows = [("Salario mínimo", "$1.927.746"), ("Auxilio de transporte", "$294.254"),
            ("Total al mes", "$2.222.000"), ("Valor del día", "$64.258")]
    content = ch("ella-tecuento", 800, 110, 330) + block(110, 130, 860,
        f'<p style="{sans(34, GD, 700)}">Te cuento:</p>'
        f'<h2 style="{disp(88, B)}max-width:640px;">así quedan las cifras</h2>'
        f'<div style="margin-top:40px;">{table(rows, T, B, MD, bold_last=False)}</div>'
        f'<p style="{sans(30, T, 500)}margin-top:26px;opacity:0.85;">Rigen desde el 1 de enero de 2027. En 2026 eran $1.750.905 de salario y $249.095 de auxilio.</p>', 18)
    s.append(root(W, H, M, art, content, "Salario 2027 · Cifras"))

    # 3 · Auxilio de transporte
    art = frame(W, H, G) + confetti(W, H, 18, [G, R], seed=203, avoid=[(60, 60, 1020, 1290)])
    content = ch("el-ojo", 770, 700, 560) + block(110, 150, 680,
        f'<p style="{sans(34, G, 700)}">Ojo con esto</p>'
        f'<h2 style="{disp(92, M)}">¿A quién le pagan auxilio de transporte?</h2>'
        f'<div style="background:{BL};border-radius:28px;padding:34px 36px;margin-top:20px;">'
        f'<p style="{sans(40, M, 500)}">A quien gane <b style="color:{G}">hasta 2 salarios mínimos</b>: hasta $3.855.492 al mes en 2027.</p></div>'
        f'<p style="{sans(36, M, 500)}max-width:600px;margin-top:10px;">No cuenta para los aportes a salud y pensión, pero sí para liquidar la prima y las cesantías.</p>', 22)
    s.append(root(W, H, B, art, content, "Salario 2027 · Auxilio"))

    # 4 · Lo que llega a la cuenta
    art = frame(W, H, B)
    rows = [("Salario", "$1.927.746"), ("− Salud (4 %)", "$77.110"), ("− Pensión (4 %)", "$77.110"),
            ("+ Auxilio de transporte", "$294.254"), ("Te llega al mes", "$2.067.780")]
    content = ch("ella-mira", 830, 100, 320) + block(110, 130, 860,
        f'<p style="{sans(34, GD, 700)}">Si ganas el mínimo</p>'
        f'<h2 style="{disp(88, B)}max-width:680px;">esto es lo que llega a tu cuenta</h2>'
        f'<div style="margin-top:34px;">{table(rows, T, B, MD, size=38, nsize=46, bold_last=True)}</div>', 18)
    s.append(root(W, H, M, art, content, "Salario 2027 · Neto"))

    # 5 · Horas extra y recargos
    art = frame(W, H, G)
    rows = [("Hora ordinaria", "$9.180"), ("Hora nocturna (+35 %)", "$12.393"), ("Extra diurna (+25 %)", "$11.475"),
            ("Extra nocturna (+75 %)", "$16.065"), ("Domingo o festivo (+90 %)", "$17.442")]
    content = ch("el-piensa", 840, 90, 330) + block(110, 120, 860,
        f'<p style="{sans(34, G, 700)}">Valor de la hora</p>'
        f'<h2 style="{disp(84, M)}max-width:700px;">Así quedan las horas extra y los recargos</h2>'
        f'<div style="margin-top:26px;">{table(rows, M, G, BL, size=36, nsize=44)}</div>'
        f'<p style="{sans(28, M, 500)}margin-top:22px;opacity:0.85;">Con jornada de 42 horas semanales. La noche empieza a las 7 p. m. Desde julio de 2027, el recargo de domingo o festivo sube al 100 %.</p>', 16)
    s.append(root(W, H, B, art, content, "Salario 2027 · Horas"))

    # 6 · Si tienes empleados
    art = frame(W, H, B) + confetti(W, H, 14, [G, R], seed=206, avoid=[(60, 60, 1020, 1290)])
    items = ["Salario y auxilio de transporte", "Aportes a seguridad social", "Caja de compensación",
             "Prima, cesantías, intereses y vacaciones"]
    rows_ = "".join(f'<div style="display:flex;gap:24px;align-items:center;background:#ffffff;border-radius:24px;padding:24px 30px;">'
                    f'<div style="flex:0 0 18px;height:18px;border-radius:9px;background:{GD};"></div>'
                    f'<p style="{sans(36, T, 500)}">{t}</p></div>' for t in items)
    content = ch("ella-lupa", 800, 760, 470) + block(110, 140, 860,
        f'<p style="{sans(34, GD, 700)}">Si tienes empleados</p>'
        f'<h2 style="{disp(88, B)}max-width:760px;">Un mínimo te cuesta más que $1.927.746</h2>'
        f'<div style="display:flex;flex-direction:column;gap:18px;margin-top:24px;max-width:640px;">{rows_}</div>'
        f'<p style="{sans(34, T, 600)}max-width:620px;margin-top:14px;">Haz las cuentas antes de la primera nómina de enero.</p>', 18)
    s.append(root(W, H, M, art, content, "Salario 2027 · Empleador"))

    # 7 · Cierre
    art = frame(W, H, G) + confetti(W, H, 60, [G, M, R], seed=207, avoid=[(80, 100, 1000, 860), (80, 1190, 1000, 1290)])
    content = ch("el-hola", 540, 860, 340) + ch("ella-saluda", 780, 850, 350) + block(110, 170, 860,
        f'<h2 style="{disp(104, M)}">Guárdalo para la {accent("primera nómina", G)} de 2027</h2>'
        f'<p style="{sans(40, M)}">Y envíaselo a quien gana el mínimo o a quien paga una nómina.</p>'
        f'<p style="{sans(34, M, 500)}margin-top:10px;">¿Dudas con tu liquidación o con la de tus empleados? Escríbenos <b style="color:{G}">NÓMINA</b> por DM.</p>', 30)
    content += (f'<p style="position:absolute;left:0;width:{W}px;top:1235px;text-align:center;{sans(28, M, 600)}">'
                f'Información general · @ordho_abogados</p>')
    s.append(root(W, H, B, art, content, "Salario 2027 · Cierre"))
    return s
