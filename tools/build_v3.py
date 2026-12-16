"""Versión reducida (V3): 4 páginas + 1 hoja de pop-ups, frame 1920 con área segura de 1140.

Reutiliza las secciones ya definidas en build_wireframes.py y las combina.
Salida: wireframes/v3/*.html  (luego html_to_svg.js -> wireframes/svg/v3/*.svg)
"""
import build_wireframes as b
from build_wireframes import e, img, btn, lnk, lbl, txt, title, col, row, f1, grid, mock, field

OUT = b.ROOT / "v3"
SEC = {p["code"]: {n: m for n, _, _, _, m in p["secs"]} for p in b.PAGES}

NAV = ["Inicio", "La Casa", "Experiencias", "Atelier & Maison", "Concierge"]


def header_v3():
    nav = "".join(f"<span>{e(i)}</span>" for i in NAV)
    return (
        '<div class="hdr"><div class="top">'
        "<div><span>ES · COP</span><span>WhatsApp</span></div>"
        '<div class="logo"><b>LINA CUADRADO</b><span>CASA CREATIVA</span></div>'
        '<div style="justify-content:flex-end"><span>Carrito (0)</span></div>'
        f'</div><div class="nav" style="align-items:center;gap:40px">{nav}'
        f'{btn("Reservar una experiencia", True, "padding:10px 18px;letter-spacing:0;text-transform:none")}</div></div>'
    )


def footer_v3():
    cols = [
        ("EXPERIENCIAS", ["Maternidad", "Recién nacidos", "Primer año", "Seguimiento", "Infancia", "Familia", "Regalar una experiencia"]),
        ("ATELIER & MAISON", ["Guías y cursos", "Mentorías", "Workshops", "Books & Albums", "Wall Collection", "Aromas de la Casa"]),
        ("LA CASA", ["Filosofía", "Los espacios", "La fundadora", "Cómo llegar"]),
        ("CONCIERGE", ["Preguntas frecuentes", "Planifica tu visita", "Políticas y condiciones", "Privacidad y datos"]),
    ]
    cc = "".join(
        f'<div class="c f1"><h6>{e(t)}</h6>{"".join(f"<span>{e(i)}</span>" for i in items)}</div>' for t, items in cols
    )
    news = col(
        '<h6 style="font-size:12px;font-weight:700;letter-spacing:.12em;color:#000">CARTAS DE LA CASA</h6>',
        txt("Novedades, lanzamientos y fechas disponibles.", 13),
        row(field("Correo electrónico", style="flex:1"), btn("Suscribirme", True), gap=0),
        txt("Instagram  ·  Facebook  ·  Pinterest  ·  WhatsApp", 13, 500, "#000"),
        gap=14,
        style="width:340px;flex:none",
    )
    return (
        f'<div class="ftr"><div class="row" style="gap:48px">{news}{cc}</div><div class="hr"></div>'
        + row(
            txt("LINA CUADRADO · CASA CREATIVA  —  SÁCHICA · BOYACÁ · COLOMBIA", 12, 500, "#666"),
            txt("Pagos seguros con Wompi · Tarjetas · PSE · Nequi", 12),
            style="justify-content:space-between",
        )
        + "</div>"
    )


def s(code, num):
    m = SEC[code][num]
    return b.to_clean(m.replace(b.header(), header_v3()).replace(b.footer(), footer_v3()))


NAVM = b.to_clean(mock(header_v3()))
FOOTM = b.to_clean(mock(footer_v3()))

# --------------------------------------------------------------------------
# Secciones nuevas
# --------------------------------------------------------------------------
HERO_AM = mock(
    col(
        col(lbl("Atelier & Maison"), title("Crear y conservar.", 56, 600),
            txt("La formación de Lina para fotógrafos y la boutique de objetos que guardan las historias de la casa.", 17, 400, "#444", "max-width:620px"),
            gap=16),
        row(
            f1(img("Foto · Lina enseñando", 420, True),
               lbl("Atelier · Crear"), title("Formación para fotógrafos y creativos", 24),
               txt("Guías digitales, cursos, mentorías y workshops.", 14), btn("Ver Atelier"), gap=14),
            f1(img("Foto · objetos de la boutique", 420, True),
               lbl("Maison · Conservar"), title("Objetos que permanecen", 24),
               txt("Books, cuadros, aromas y piezas personalizadas.", 14), btn("Ver Maison"), gap=14),
            gap=24),
        gap=48),
    "padding:80px",
)


def divider(tag, t, d):
    return mock(
        row(col(lbl(tag), title(t, 40), gap=12), txt(d, 15, 400, "#444", "max-width:460px"),
            style="justify-content:space-between;align-items:flex-end;border-top:1px solid #000;padding-top:32px"),
        "padding:80px 80px 0",
    )


def modal(name, origin, *inner, side=None):
    """Banda de 1920 con la página oscurecida y la ventana emergente en el área segura."""
    tag = (f'<div class="row" style="justify-content:space-between;align-items:center">'
           f'<span class="lbl" style="color:#fff">Pop-up · {e(name)}</span>'
           f'<span style="font-size:12px;color:#f2f2f2">{e(origin)}</span></div>')
    top = (f'<div class="row mtop" style="justify-content:space-between;align-items:center">'
           f'<span style="font-size:13px;font-weight:600;color:#000">{e(name)}</span><span style="font-size:18px;color:#000">✕</span></div>')
    panel = f'<div class="ovl" style="{"width:" + str(side) + "px;align-self:flex-end;" if side else ""}">{top}{"".join(inner)}</div>'
    return mock(col(tag, panel, gap=20), "padding:72px 0;background:#7a7a7a")


EXP_DETAIL = b.mock(
    row(
        col(img("Galería · fotos reales de maternidad", 420), row(*[img("", 84, style="flex:1") for _ in range(4)], gap=8),
            gap=8, style="width:440px;flex:none"),
        f1(lbl("Experiencia · Maternidad"), title("La espera", 40),
           txt("Sesión de fotos de maternidad en Boyacá. Una pausa para vivir la espera en familia, en los espacios de la casa.", 15, 400, "#444"),
           row(*[col(lbl(k), txt(v, 14, 500, "#000"), gap=4) for k, v in [("Mejor momento", "Semanas 28–34"), ("Duración", "2–3 horas"), ("Lugar", "Casa · Sáchica")]], gap=40),
           row(btn("Ver modalidades y precios", True), btn("Preguntas frecuentes"), gap=12),
           gap=18, style="justify-content:center"),
        gap=48),
    "padding:40px",
)


CART = b.mock(
    col(
        *[row(img("Foto", 96, style="width:80px;flex:none"),
              f1(txt(n, 14, 600, "#000"), txt(d, 13), txt("$ 000.000", 14, 500, "#000"), gap=4), txt("✕", 13), gap=16)
          for n, d in [("The Heritage Book", "Lino natural · personalizado"), ("Aroma de la Casa", "Vela · 200 g")]],
        '<div class="hr"></div>',
        row(txt("Subtotal", 14, 500, "#000"), txt("$ 000.000", 14, 600, "#000"), style="justify-content:space-between"),
        txt("Envío e impuestos se calculan en el pago.", 12),
        btn("Ir a pagar", True, "width:100%"), lnk("Seguir comprando"),
        gap=20),
    "padding:32px",
)

# --------------------------------------------------------------------------
# Páginas
# --------------------------------------------------------------------------
SITE = [
    ("01", "inicio", "Inicio",
     [NAVM] + [s("01", n) for n in ["02", "03", "04", "05", "06", "07", "08", "09", "12", "13"]] + [FOOTM]),
    ("02", "la-casa", "La Casa + Concierge",
     [NAVM] + [s("02", n) for n in ["02", "03", "04", "05", "06", "07"]]
     + [s("10", "05"), s("02", "09"), s("10", "07"), FOOTM]),
    ("03", "experiencias", "Experiencias",
     [NAVM] + [s("03", n) for n in ["02", "03", "04", "05", "06"]] + [s("04", "09"), FOOTM]),
    ("04", "atelier-maison", "Atelier & Maison",
     [NAVM, b.to_clean(HERO_AM),
      b.to_clean(divider("Atelier · Crear", "Formación con Lina", "Guías digitales, cursos, mentorías privadas y workshops presenciales para fotógrafos y creativos."))]
     + [s("06", n) for n in ["04", "06", "07"]]
     + [b.to_clean(divider("Maison · Conservar", "La boutique de la casa", "Pocas piezas, hechas a mano o bajo pedido, para conservar las historias."))]
     + [s("08", n) for n in ["03", "05", "06", "08"]] + [FOOTM]),
    ("05", "pop-ups", "Pop-ups",
     [
         b.to_clean(modal("Detalle de experiencia", "Se abre desde cada tarjeta de Experiencias e Inicio", EXP_DETAIL, SEC["04"]["05"])),
         b.to_clean(modal("Reserva · Paso 1 · Modalidad y fecha", "Se abre con “Reservar”", SEC["05"]["03"])),
         b.to_clean(modal("Reserva · Paso 2 · Personaliza y tus datos", "Mismo pop-up, siguiente paso", SEC["05"]["04"], SEC["05"]["05"])),
         b.to_clean(modal("Reserva · Paso 3 · Pago del anticipo", "Mismo pop-up, último paso", SEC["05"]["06"])),
         b.to_clean(modal("Reserva confirmada", "Después del pago (también llega por correo y WhatsApp)", SEC["05"]["07"])),
         b.to_clean(modal("Recomendador de experiencias", "Se abre desde Concierge en Inicio y Experiencias", SEC["10"]["03"])),
         b.to_clean(modal("Vista de producto o curso", "Se abre desde Atelier & Maison", SEC["09"]["02"])),
         b.to_clean(modal("Carrito", "Panel lateral desde el ícono del carrito", CART, side=480)),
     ]),
]

MODAL_CSS = """
.clean .ovl{background:#fff;display:flex;flex-direction:column;box-shadow:0 16px 48px rgba(0,0,0,.25)}
.clean .ovl .mtop{padding:18px 32px;border-bottom:1px solid #ccc}
.clean .ovl .mock{width:100%!important;padding:40px!important;border:none;background:#fff}
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.html"):
        f.unlink()
    for code, slug, name, secs in SITE:
        html = b.doc(f"{code} {name} — 1920", f'<div class="clean">{"".join(secs)}</div>', b.FRAME, b.FRAME, b.CLEAN_CSS + MODAL_CSS)
        (OUT / f"{code}-{slug}.html").write_text(html, encoding="utf-8")
        print(code, name, len(secs), "secciones")


if __name__ == "__main__":
    main()
