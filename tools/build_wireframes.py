#!/usr/bin/env python3
"""Genera los wireframes en blanco y negro de Lina Cuadrado · Casa Creativa.

Salida (carpeta wireframes/):
  index.html                 Portada: arquitectura, mapa del sitio, leyenda y enlaces.
  anotado/NN-pagina.html     Cada sección numerada con su nota explicativa al lado.
  completo/NN-pagina.html    La misma página con las secciones pegadas (vista final).

Uso:  python3 tools/build_wireframes.py
"""
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parent.parent / "wireframes"

# --------------------------------------------------------------------------
# Estilos
# --------------------------------------------------------------------------
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;background:#f2f2f2;color:#1f1f1f;-webkit-font-smoothing:antialiased}
a{color:inherit}
.page{display:flex;flex-direction:column;gap:32px;padding:80px;width:2048px}
.page.completa{width:1600px}
.ph{display:flex;flex-direction:column;gap:10px;padding-bottom:24px}
.ph .code{font-size:14px;font-weight:600;letter-spacing:.1em;color:#737373;text-transform:uppercase}
.ph h1{font-size:56px;font-weight:700;color:#000;letter-spacing:-.01em}
.ph p{font-size:18px;line-height:1.5;color:#404040;max-width:1400px}
.ph .nav{display:flex;gap:16px;font-size:13px;margin-top:8px}
.ph .nav a{text-decoration:underline}
.sec{display:flex;gap:48px;align-items:flex-start}
.mock{width:1440px;background:#fff;border:1px solid #bfbfbf;position:relative;flex:none}
.desk{width:1440px;background:#fff;box-shadow:0 8px 32px rgba(0,0,0,.12)}
.desk .mock{border:none}
.badge{position:absolute;top:12px;left:12px;background:#000;color:#fff;font-size:12px;font-weight:700;padding:6px 10px;z-index:2}
.note{width:400px;flex:none;background:#fff;border:1px solid #000;padding:28px;display:flex;flex-direction:column;gap:14px}
.note .nh{display:flex;gap:12px;align-items:center}
.note .nb{background:#000;color:#fff;font-size:12px;font-weight:700;padding:6px 10px;flex:none}
.note .nt{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#000}
.note .nd{font-size:14px;line-height:1.5;color:#333}
.note .nl{font-size:10px;font-weight:600;letter-spacing:.12em;color:#737373;text-transform:uppercase}
.note ul{list-style:none;display:flex;flex-direction:column;gap:6px}
.note li{font-size:13px;line-height:1.45;color:#333;padding-left:14px;position:relative}
.note li:before{content:"";position:absolute;left:0;top:7px;width:5px;height:5px;background:#000}
.col{display:flex;flex-direction:column}
.row{display:flex}
.f1{flex:1;min-width:0}
.grid{display:grid}
.img{background:#e0e0e0;display:flex;align-items:center;justify-content:center;text-align:center;font-size:11px;font-weight:500;letter-spacing:.12em;color:#737373;text-transform:uppercase;padding:8px}
.img.dk{background:#b8b8b8;color:#3a3a3a}
.bar{height:10px;background:#d1d1d1;border-radius:2px}
.btn{width:fit-content;display:inline-flex;align-items:center;justify-content:center;border:1px solid #000;background:#fff;color:#000;padding:14px 28px;font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;white-space:nowrap}
.btn.fill{background:#000;color:#fff}
.lnk{font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;text-decoration:underline;color:#000}
.lbl{font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#737373}
.chip{width:fit-content;display:inline-flex;border:1px solid #000;padding:10px 18px;font-size:11px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;background:#fff;color:#000}
.chip.on{background:#000;color:#fff}
.pill{display:inline-flex;align-self:flex-start;background:#000;color:#fff;padding:4px 8px;font-size:10px;font-weight:600;letter-spacing:.1em;text-transform:uppercase}
.field{border:1px solid #999;background:#fff;height:48px;display:flex;align-items:center;padding:0 16px;font-size:13px;color:#8c8c8c}
.box{border:1px solid #ccc;padding:28px}
.box.blk{border-color:#000}
.t{color:#000}
.muted{color:#666}
.hr{height:1px;background:#ccc}
.acc{display:flex;justify-content:space-between;padding:18px 0;border-top:1px solid #ccc;font-size:14px;font-weight:500;color:#000}
.circ{border-radius:50%;flex:none}
.hdr{display:flex;flex-direction:column;gap:18px;padding:20px 40px 0;border-bottom:1px solid #ccc;background:#fff}
.hdr .top{display:flex;align-items:center}
.hdr .top>div{flex:1;display:flex;align-items:center;gap:16px;white-space:nowrap;font-size:12px;color:#4d4d4d}
.hdr .logo{flex-direction:column;gap:2px!important;justify-content:center}
.hdr .logo b{font-size:26px;font-weight:600;letter-spacing:.2em;color:#000}
.hdr .logo span{font-size:10px;font-weight:500;letter-spacing:.6em;color:#4d4d4d}
.hdr .nav{display:flex;justify-content:center;gap:40px;padding-bottom:18px;font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#000}
.ftr{background:#ebebeb;padding:72px 80px 32px;display:flex;flex-direction:column;gap:56px}
.ftr h6{font-size:12px;font-weight:700;letter-spacing:.12em;color:#000;margin-bottom:4px}
.ftr .c{display:flex;flex-direction:column;gap:10px;font-size:13px;color:#4d4d4d}
.cover{width:2048px;padding:96px;background:#fff;display:flex;flex-direction:column;gap:56px}
@media (max-width:899px){
.page{width:1600px!important}
.sec{flex-direction:column;gap:20px}
.note{width:1440px;padding:56px;gap:24px}
.note .nb{font-size:44px;padding:10px 18px}.note .nt{font-size:52px}
.note .nd{font-size:60px}.note .nl{font-size:40px}.note li{font-size:56px;padding-left:36px}
.note li:before{width:14px;height:14px;top:28px}
.ph .code{font-size:44px}.ph h1{font-size:120px}.ph p{font-size:60px}.ph .nav{font-size:56px;gap:48px}
}
"""


# --------------------------------------------------------------------------
# Piezas básicas
# --------------------------------------------------------------------------
def e(s):
    return escape(s, quote=False)


def img(label="Imagen", h=300, dark=False, style=""):
    return f'<div class="img{" dk" if dark else ""}" style="height:{h}px;{style}">{e(label)}</div>'


def bars(widths, gap=10, align="flex-start"):
    inner = "".join(f'<div class="bar" style="width:{w}px"></div>' for w in widths)
    return f'<div class="col" style="gap:{gap}px;align-items:{align}">{inner}</div>'


def btn(t, fill=False, style=""):
    return f'<span class="btn{" fill" if fill else ""}" style="{style}">{e(t)}</span>'


def lnk(t):
    return f'<span class="lnk">{e(t)}</span>'


def lbl(t, style=""):
    return f'<span class="lbl" style="{style}">{e(t)}</span>'


def chip(t, on=False):
    return f'<span class="chip{" on" if on else ""}">{e(t)}</span>'


def pill(t):
    return f'<span class="pill">{e(t)}</span>'


def txt(t, size=14, w=400, color="#666", style=""):
    return f'<div style="font-size:{size}px;font-weight:{w};color:{color};line-height:1.45;{style}">{e(t)}</div>'


def title(t, size=32, w=600, style=""):
    return f'<div style="font-size:{size}px;font-weight:{w};color:#000;line-height:1.2;{style}">{e(t)}</div>'


def col(*items, gap=16, style=""):
    return f'<div class="col" style="gap:{gap}px;{style}">{"".join(items)}</div>'


def row(*items, gap=24, style=""):
    return f'<div class="row" style="gap:{gap}px;{style}">{"".join(items)}</div>'


def f1(*items, gap=10, style=""):
    return f'<div class="col f1" style="gap:{gap}px;{style}">{"".join(items)}</div>'


def grid(n, *items, gap=24, style=""):
    return f'<div class="grid" style="grid-template-columns:repeat({n},1fr);gap:{gap}px;{style}">{"".join(items)}</div>'


def card(h, label, *caps, dark=False):
    return f1(img(label, h, dark), *caps)


def field(ph, h=48, style=""):
    return f'<div class="field" style="height:{h}px;{"align-items:flex-start;padding-top:14px;" if h > 48 else ""}{style}">{e(ph)}</div>'


def acc(t, sign="+"):
    return f'<div class="acc"><span>{e(t)}</span><span>{sign}</span></div>'


def head(t, right=None):
    r = lnk(right) if right else ""
    return row(title(t), r, style="justify-content:space-between;align-items:flex-end")


def circle(d, shade="#d9d9d9", border="#808080"):
    return f'<div class="circ" style="width:{d}px;height:{d}px;background:{shade};border:1px solid {border}"></div>'


def split(left, right, left_w=720, h=None, pad=96, img_right=False, label="Foto"):
    """Bloque mitad imagen / mitad texto."""
    hh = h or 680
    im = img(label, hh, style=f"width:{left_w}px;flex:none")
    tx = f'<div class="col f1" style="gap:24px;justify-content:center;padding:{pad}px">{right}</div>'
    return (tx + im) if img_right else (im + tx)


# Mock (contenedor de cada sección)
def mock(inner, style="", dir="col"):
    d = "flex-direction:column" if dir == "col" else "flex-direction:row"
    return f'<div class="mock" style="display:flex;{d};{style}">{inner}</div>'


# --------------------------------------------------------------------------
# Componentes repetidos
# --------------------------------------------------------------------------
NAV_ITEMS = ["Inicio", "La Casa", "Experiencias", "Atelier", "Maison", "Journal", "Concierge"]


def header():
    nav = "".join(f"<span>{e(i)}</span>" for i in NAV_ITEMS)
    return (
        '<div class="hdr"><div class="top">'
        "<div><span>ES · COP</span><span>Sáchica · Colombia</span></div>"
        '<div class="logo"><b>LINA CUADRADO</b><span>CASA CREATIVA</span></div>'
        f'<div style="justify-content:flex-end"><span>Buscar</span><span>Mi universo</span><span>Carrito (0)</span>{btn("Reservar una experiencia", True, "padding:10px 18px")}</div>'
        f'</div><div class="nav">{nav}</div></div>'
    )


def checkout_header():
    return (
        '<div class="hdr" style="padding-bottom:20px"><div class="top">'
        "<div><span>‹ Volver</span></div>"
        '<div class="logo"><b>LINA CUADRADO</b><span>CASA CREATIVA</span></div>'
        '<div style="justify-content:flex-end"><span>Reserva segura</span><span>¿Necesitas ayuda? Concierge</span></div>'
        "</div></div>"
    )


def footer():
    cols = [
        ("EXPERIENCES", ["Maternidad", "Recién nacidos", "Primer año", "Seguimiento", "Infancia", "Familia", "Regalar una experiencia"]),
        ("ATELIER", ["Guías digitales", "Mentorías", "Asesorías creativas", "Cursos", "Workshops"]),
        ("MAISON", ["Books & Albums", "Wall Collection", "Home Fragrances", "Memory Objects", "The Art of Giving"]),
        ("LA CASA", ["Filosofía", "Espacios", "Fundadora", "Equipo", "Journal"]),
        ("CONCIERGE", ["Preguntas frecuentes", "Asesoría", "Planifica tu visita", "Políticas y condiciones", "Privacidad y datos"]),
    ]
    cc = "".join(
        f'<div class="c f1"><h6>{e(t)}</h6>{"".join(f"<span>{e(i)}</span>" for i in items)}</div>' for t, items in cols
    )
    news = col(
        '<h6 style="font-size:12px;font-weight:700;letter-spacing:.12em;color:#000">CARTAS DE LA CASA</h6>',
        txt("Novedades, lanzamientos y artículos del Journal.", 13),
        row(field("Correo electrónico", style="flex:1"), btn("Suscribirme", True), gap=0),
        txt("Instagram  ·  Facebook  ·  Pinterest  ·  WhatsApp", 13, 500, "#000"),
        gap=14,
        style="width:360px;flex:none",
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


def m_nav():
    return mock(header())


def m_foot():
    return mock(footer())


NAV_NOTE = ["Mismo menú del Home: logo, menú principal, Mi universo, carrito y botón “Reservar una experiencia”"]
FOOT_NOTE = ["Mismo footer del Home"]


# --------------------------------------------------------------------------
# Render de páginas
# --------------------------------------------------------------------------
def note_html(num, ttl, desc, items):
    li = "".join(f"<li>{e(i)}</li>" for i in items)
    lst = f'<div class="nl">Qué información lleva</div><ul>{li}</ul>' if items else ""
    return (
        f'<div class="note"><div class="nh"><span class="nb">{num}</span><span class="nt">{e(ttl)}</span></div>'
        f'<div class="nd">{e(desc)}</div>{lst}</div>'
    )


def with_badge(m, num):
    return m.replace('<div class="mock"', f'<div class="mock" data-sec="{num}"', 1).replace(
        ">", f'><span class="badge">{num}</span>', 1
    )


SEARCH = ("Wireframes en blanco y negro de un sitio web para una casa creativa de fotografía: "
          "secciones numeradas con notas explicativas y vistas completas de cada página. "
          "Se navega por las páginas desde un índice; parecido a un prototipo o mapa de sitio.")

# Ajusta la página al ancho de la pantalla (celular). En pantallas angostas,
# la versión anotada apila la nota debajo de cada sección.
FIT = """<script>{const W=%d;function fit(){const w=Math.min(window.innerWidth,screen.width||window.innerWidth);const base=w<900?%d:W;document.documentElement.style.zoom=w<base?(w/base):1}fit();addEventListener('resize',fit)}</script>"""


def doc(title_, body, width, mbase=1600, extra_css=""):
    return (
        "<!DOCTYPE html>\n<html lang=\"es\" style=\"color-scheme:light\"><head><meta charset=\"utf-8\">"
        f"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,minimum-scale=1\"><title>{e(title_)}</title>"
        f"<meta name=\"claude:search\" content=\"{SEARCH}\">"
        f"<style>{CSS}{extra_css}</style></head><body>{body}{FIT % (width, mbase)}</body></html>\n"
    )


PAGES = []


def page(code, slug, name, purpose, phase):
    p = {"code": code, "slug": slug, "name": name, "purpose": purpose, "phase": phase, "secs": []}
    PAGES.append(p)

    def add(ttl, desc, items, m):
        num = f"{len(p['secs']) + 1:02d}"
        p["secs"].append((num, ttl, desc, items, m))

    return add


def render(p):
    fname = f"{p['code']}-{p['slug']}.html"
    hdr = (
        f'<div class="ph"><span class="code">Página {p["code"]} · {e(p["phase"])}</span><h1>{e(p["name"])}</h1>'
        f'<p>{e(p["purpose"])}</p>'
    )
    # anotado
    secs = "".join(
        f'<div class="sec">{with_badge(m, n)}{note_html(n, t, d, it)}</div>' for n, t, d, it, m in p["secs"]
    )
    body = (
        f'<div class="page">{hdr}<div class="nav"><a href="../index.html">← Índice</a>'
        f'<a href="../completo/{fname}">Ver vista completa →</a></div></div>{secs}</div>'
    )
    (ROOT / "anotado" / fname).write_text(doc(f"{p['code']} {p['name']} — anotado", body, 2048), encoding="utf-8")
    # completo
    stack = "".join(m for _, _, _, _, m in p["secs"])
    body = (
        f'<div class="page completa">{hdr}<div class="nav"><a href="../index.html">← Índice</a>'
        f'<a href="../anotado/{fname}">Ver versión anotada →</a></div></div><div class="desk">{stack}</div></div>'
    )
    (ROOT / "completo" / fname).write_text(doc(f"{p['code']} {p['name']} — vista completa", body, 1600), encoding="utf-8")
    return fname


# ==========================================================================
# 01 HOME
# ==========================================================================
add = page("01", "home", "Home", "Cuenta la historia de la casa y presenta las tres líneas de negocio (Experiences, Atelier y Maison) sin perder coherencia. Debe enamorar, explicar, resolver dudas y llevar a reservar o comprar.", "Fase 1")

add("Menú principal", "Menú horizontal elegante con el logo centrado. El carrito, el acceso a Mi universo y el botón de reserva siempre visibles. En celular se convierte en menú desplegable.",
    ["Logo: Lina Cuadrado · Casa Creativa", "Inicio, La Casa, Experiencias, Atelier, Maison, Journal, Concierge", "Cada opción abre un submenú (ej. Experiencias: Maternidad, Newborn, Primer año, Seguimiento, Infancia, Familia, Celebraciones)", "Mi universo (área privada) y carrito", "Botón fijo “Reservar una experiencia”"], m_nav())

add("Bienvenida e impacto emocional", "Video cinematográfico de 10 a 20 segundos: arquitectura, llegada de las familias, niños jugando, texturas y momentos reales. Sin sonido automático, con versión liviana para celular e imagen alternativa.",
    ["Video de la casa a pantalla completa", "Antetítulo: UN DESTINO PARA SENTIR", "Título: Hay momentos que merecen vivirse de otra manera.", "Frase: Una casa creativa donde la fotografía, los espacios y las emociones se encuentran.", "Botón “Descubre nuestro universo”", "Ubicación: Sáchica · Villa de Leyva · Colombia"],
    mock(col(lbl("Video cinematográfico de la casa · 10–20 s · sin sonido", "color:#404040"), lbl("Un destino para sentir", "color:#000;letter-spacing:.3em"),
             title("Hay momentos que merecen vivirse de otra manera.", 52, 600, "max-width:900px;text-align:center"),
             txt("Una casa creativa donde la fotografía, los espacios y las emociones se encuentran.", 18, 400, "#333"),
             btn("Descubre nuestro universo", True), txt("SÁCHICA · VILLA DE LEYVA · COLOMBIA", 12, 500, "#333", "letter-spacing:.2em;margin-top:24px"),
             gap=22, style="align-items:center"), "height:820px;background:#bdbdbd;justify-content:center;align-items:center"))

add("Descubrir la casa", "Presenta la filosofía del estudio y la casa como destino: arquitectura real, espacios interiores y exteriores, privacidad.",
    ["Antetítulo: NUESTRA FILOSOFÍA", "Título: Una pausa del ruido.", "Texto: Un lugar pensado para salir de la rutina, compartir en familia…", "Fotos reales de la arquitectura y los espacios", "Botón “Descubre La Casa”"],
    mock(split("", col(lbl("Nuestra filosofía"), title("Una pausa del ruido.", 44), txt("Un lugar pensado para salir de la rutina, compartir en familia y disfrutar de una experiencia que va mucho más allá de una fotografía.", 16, 400, "#444", "max-width:460px"), btn("Descubre La Casa"), gap=24), 760, 720, label="Arquitectura real de la casa") + "", dir="row"))

exps = [("La espera", "Maternidad"), ("Los primeros días", "Recién nacidos"), ("Su primer año", "Primer cumpleaños"), ("Crecer juntos", "Seguimiento de bebés"), ("Pequeñas aventuras", "Infancia"), ("Nuestro tiempo", "Familia")]
add("Descubre nuestras experiencias", "Las seis experiencias principales, cada una con nombre emocional + nombre descriptivo (para que se entienda y Google la posicione). Cada tarjeta lleva a su propia página comercial.",
    ["6 experiencias con foto vertical real", "Nombre emocional (La espera) + descriptivo (Maternidad)", "Enlace a la página de cada experiencia", "Franja para celebraciones: bautizos, primeras comuniones y campañas de temporada"],
    mock(col(head("Descubre nuestras experiencias", "Ver todas"),
             grid(3, *[card(440, "Foto " + d, title(n, 20, 500), lbl(d), lnk("Descubrir")) for n, d in exps], gap=24),
             row(txt("También celebramos: bautizos · primeras comuniones · campañas de temporada", 14, 500, "#000"), lnk("Ver celebraciones"), style="justify-content:space-between;border-top:1px solid #ccc;padding-top:24px"),
             gap=40), "padding:80px"))

steps = [("01", "Antes de llegar", "Asesoría personalizada, preparación del vestuario y elección de espacios."), ("02", "Una bienvenida especial", "Privacidad, aromas, música, atención y pequeños detalles."), ("03", "El tiempo para compartir", "Dirección fotográfica, conexión, juegos y emociones reales."), ("04", "Lo que permanece", "Fotografías y objetos cuidadosamente elaborados para conservar las historias familiares.")]
add("Así se vive una experiencia", "Explica el recorrido completo de una experiencia en 4 momentos. Reduce la incertidumbre: la familia entiende qué va a pasar antes, durante y después.",
    ["4 momentos con foto: Antes de llegar, Una bienvenida especial, El tiempo para compartir, Lo que permanece", "Texto corto de cada momento", "Botón para encontrar la experiencia ideal"],
    mock(col(title("Así se vive una experiencia", 36, 600, "text-align:center"),
             grid(4, *[f1(img("Foto momento " + n, 320), lbl(n), title(t, 18, 600), txt(d, 14)) for n, t, d in steps], gap=24),
             btn("Encuentra tu experiencia"), gap=48, style="align-items:center"), "padding:80px"))

add("La mirada detrás de la casa", "Presenta a Lina como fundadora, fotógrafa, empresaria y directora creativa, y al equipo. También conecta con Atelier: Lina como referente para otros fotógrafos.",
    ["Retrato de Lina", "Trayectoria, filosofía y enfoque documental emocional", "Presentación breve del equipo", "Enlaces: “Conoce a Lina” y “Formación con Lina (Atelier)”"],
    mock(row(img("Retrato de Lina Cuadrado", 760, style="width:620px;flex:none"),
             f1(lbl("La mirada detrás de la casa"), title("Lina Cuadrado", 44), txt("Fundadora · Fotógrafa · Directora creativa", 14, 500, "#000"),
                bars([560, 540, 560, 500, 320]), row(*[f1(img("Equipo", 140), txt("Nombre · rol", 12)) for _ in range(3)], gap=16, style="max-width:520px;margin-top:8px"),
                row(lnk("Conoce a Lina"), lnk("Formación con Lina · Atelier"), gap=32), gap=20, style="padding:80px;justify-content:center"), gap=0)))

add("Atelier — Un espacio para crear", "Puerta de entrada a la línea de formación para fotógrafos y profesionales creativos. Tono distinto al de familias, pero dentro de la misma identidad.",
    ["Antetítulo: ATELIER", "Título: Compartir una manera diferente de crear.", "Texto: Formación, mentorías y recursos para fotógrafos…", "Accesos: Guías · Mentorías · Asesorías · Cursos · Workshops", "Botón “Explora Atelier”"],
    mock(row(f1(lbl("Atelier"), title("Compartir una manera diferente de crear.", 40, 600, "max-width:520px"),
                txt("Formación, mentorías y recursos para fotógrafos y profesionales que desean construir proyectos con identidad propia.", 16, 400, "#444", "max-width:500px"),
                row(*[chip(c) for c in ["Guías", "Mentorías", "Asesorías", "Cursos", "Workshops"]], gap=8, style="flex-wrap:wrap"), btn("Explora Atelier", True), gap=24, style="padding:96px;justify-content:center"),
             img("Lina enseñando · workshop en la casa", 640, style="width:720px;flex:none"), gap=0)))

add("Maison — Objetos que permanecen", "Puerta de entrada a la boutique. No es una tienda con cientos de productos: es una selección pequeña, con narrativa y buenas fotos de producto.",
    ["Antetítulo: MAISON", "Título: Un pedacito de nuestra casa en la tuya.", "Texto: Una selección de objetos, aromas, álbumes y piezas personalizadas…", "3–4 piezas destacadas (books, cuadros, aromas)", "Botón “Descubre la boutique”"],
    mock(col(row(f1(lbl("Maison"), title("Un pedacito de nuestra casa en la tuya.", 40, 600, "max-width:560px"), gap=16),
                 f1(txt("Una selección de objetos, aromas, álbumes y piezas personalizadas para acompañar las historias de cada hogar.", 16, 400, "#444"), btn("Descubre la boutique"), gap=20, style="align-items:flex-start;justify-content:flex-end"), gap=80),
             grid(4, *[card(400, f"Foto producto · {c}", title(n, 15, 500), txt("Desde $ 000.000", 13)) for c, n in [("Book", "The Heritage Book"), ("Cuadro", "Wall Collection"), ("Aroma", "Aroma de la Casa"), ("Regalo", "The Art of Giving")]]), gap=48), "padding:80px"))

add("Historias de quienes nos visitan", "Testimonios reales de familias, con fotos autorizadas, videos y ciudad de origen. Destacar a quienes viajaron desde otras ciudades para visitar la casa.",
    ["2–3 testimonios con foto o video", "Nombre, experiencia vivida y ciudad de origen (ej. “Viajaron desde Medellín”)", "Cita corta", "Acceso a más historias"],
    mock(col(head("Historias de quienes nos visitan", "Ver más historias"),
             row(f1(img("Video testimonio · familia", 420, True), gap=0, style="flex:1.3"),
                 *[f1(img("Foto autorizada", 260), lbl(f"Familia · viajaron desde {c}"), bars([300, 280, 200]), gap=12) for c in ["Medellín", "Bogotá"]], gap=24),
             gap=40), "padding:80px"))

add("Colecciones y lanzamientos", "Espacio dinámico que cambia según la temporada (Navidad, Día de la Madre, nuevas experiencias, cursos, workshops, productos). Se actualiza desde el panel administrativo.",
    ["Banner de la colección o campaña del momento", "Título y texto corto", "Botón a la página de la colección", "2 lanzamientos secundarios (curso, workshop, producto)"],
    mock(row(f1(f'<div class="img dk" style="height:520px;flex-direction:column;gap:16px;color:#000">{lbl("Colección de temporada · editable", "color:#333")}<div style="font-size:36px;font-weight:600;letter-spacing:0;text-transform:none">Nombre de la colección</div>{btn("Descubrir la colección", True)}</div>', gap=0, style="flex:2"),
             f1(card(248, "Lanzamiento · Workshop", lbl("Nuevo workshop")), card(206, "Lanzamiento · Producto", lbl("Edición limitada")), gap=24), gap=24), "padding:80px"))

arts = [("Maternidad", "El mejor momento para fotografiar tu embarazo."), ("Destino", "Un fin de semana en familia cerca de Villa de Leyva."), ("Estilo", "Cómo elegir el vestuario para tus fotografías familiares.")]
add("Journal", "La revista de la casa: maternidad, infancia, familia, fotografía, creatividad, estilo de vida y viajes a Villa de Leyva. Atrae visitas desde Google.",
    ["3 artículos recientes", "Categoría, título y foto", "Enlace “Ver el Journal”"],
    mock(col(head("Journal · La revista de la casa", "Ver el Journal"), grid(3, *[card(320, "Foto artículo", lbl(c), title(t, 18, 500)) for c, t in arts]), gap=40), "padding:80px"))

add("Concierge", "Atención personalizada en digital: la asesora virtual, el recomendador de experiencias y las preguntas frecuentes en un solo bloque.",
    ["Recomendador: “¿Qué momento deseas conservar?”", "Acceso a la asesora virtual Concierge de la Casa", "3–4 preguntas frecuentes destacadas", "Enlace a todas las preguntas"],
    mock(row(col(lbl("Concierge · Casa Creativa"), title("Cada familia tiene una historia diferente.", 36, 600, "max-width:520px"), txt("¿Qué momento deseas conservar?", 16, 500, "#000"),
                 row(*[chip(c, i == 0) for i, c in enumerate(["Embarazo", "Recién nacido", "Primer año", "Familia"])], gap=8, style="flex-wrap:wrap"),
                 row(btn("Encuentra tu experiencia", True), btn("Hablar con Concierge"), gap=12), gap=22, style="flex:1"),
             f1(title("Preguntas frecuentes", 20), acc("¿Con cuánta anticipación debo reservar?"), acc("¿Cómo funciona el anticipo?"), acc("¿Qué incluye la asesoría de vestuario?"), acc("¿Cómo llego a Sáchica?"), lnk("Ver todas las preguntas"), gap=0), gap=80), "padding:80px"))

add("Reserva y planifica tu visita", "Cierre comercial del Home: disponibilidad, acceso a reservas, ubicación, recomendaciones de viaje y canales de atención.",
    ["Botón principal “Consultar disponibilidad”", "Ubicación con mapa (Sáchica, cerca de Villa de Leyva)", "Recomendaciones de viaje y hospedaje", "Canales: WhatsApp, correo, horario"],
    mock(row(f1(lbl("Reserva y planifica tu visita"), title("Te esperamos en la casa.", 40), bars([460, 420]), row(btn("Consultar disponibilidad", True), btn("Cómo llegar"), gap=12),
                row(*[f1(txt(t, 13, 600, "#000"), txt(d, 13)) for t, d in [("WhatsApp", "+57 000 000 0000"), ("Horario", "Lunes a sábado"), ("Ubicación", "Sáchica, Boyacá")]], gap=24, style="margin-top:16px"), gap=20, style="padding:80px;justify-content:center"),
             img("Mapa · Sáchica / Villa de Leyva", 600, style="width:620px;flex:none"), gap=0)))

add("Footer", "Cierre de todas las páginas, organizado por las tres divisiones.", ["Newsletter (Cartas de la Casa)", "Enlaces por división: Experiences, Atelier, Maison, La Casa, Concierge", "Políticas legales, redes sociales y medios de pago"], m_foot())

# ==========================================================================
# 02 LA CASA
# ==========================================================================
add = page("02", "la-casa", "La Casa", "Posiciona el estudio como un destino en sí mismo. La familia debe entender por qué vale la pena viajar hasta Sáchica para vivir una experiencia aquí.", "Fase 1")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Hero de La Casa", "Video o foto de la arquitectura y el paisaje, con el título de la página.", ["Video/foto de la casa y el entorno", "Título: La Casa", "Frase: El verdadero lujo es el tiempo que compartimos."],
    mock(col(lbl("Video de la arquitectura y el paisaje", "color:#404040"), title("La Casa", 64), txt("El verdadero lujo es el tiempo que compartimos.", 18, 400, "#333"), gap=14), "height:700px;background:#bdbdbd;justify-content:flex-end;padding:80px"))
add("Filosofía", "La esencia de la casa en pocas líneas: desconexión del ruido, tranquilidad, privacidad y atención personalizada.", ["Antetítulo: Nuestra filosofía", "Texto corto (3–4 líneas), en tipografía grande"],
    mock(col(lbl("Nuestra filosofía"), title("Un lugar para salir de la rutina, compartir en familia y vivir una experiencia que va mucho más allá de una fotografía.", 32, 500, "max-width:980px;text-align:center;line-height:1.4"), gap=24, style="align-items:center"), "padding:140px 200px"))
add("Nuestra historia", "Cómo nació la casa creativa y por qué está en Sáchica.", ["Foto de archivo o de los inicios", "Título", "Historia (2–3 párrafos)"],
    mock(split("", col(lbl("Nuestra historia"), title("Cómo nació la casa", 40), bars([500, 480, 500, 460, 490, 300]), gap=22), 680, 640, img_right=True, label="Foto de la historia"), dir="row"))
spaces = ["Jardín y exteriores", "Sala principal", "Espacio de maternidad", "Habitación newborn", "Patio y luz natural"]
add("Los espacios", "Recorrido visual por los espacios reales: interiores, exteriores y naturaleza. Fotos con sus proporciones originales, sin mosaicos interminables.",
    ["4–6 espacios con foto real", "Nombre de cada espacio", "Para qué experiencia se usa"],
    mock(col(head("Los espacios"), row(f1(img(spaces[0], 640), lbl(spaces[0]), style="flex:1.4"), f1(img(spaces[1], 300), lbl(spaces[1]), img(spaces[2], 268), lbl(spaces[2]), gap=10), gap=24),
             grid(2, *[f1(img(s, 360), lbl(s)) for s in spaces[3:]]), gap=32), "padding:80px"))
add("Así te recibimos", "Los detalles que hacen única la visita: privacidad, aromas, música, atención.", ["4 detalles con foto o ícono", "Texto corto de cada uno"],
    mock(col(title("Así te recibimos", 36, 600, "text-align:center"), grid(4, *[f1(img("Foto · " + t, 260), title(t, 18), txt("Texto corto del detalle.", 14)) for t in ["Privacidad", "Aromas", "Música", "Atención personal"]]), gap=48), "padding:80px"))
add("La fundadora", "Lina como fundadora, fotógrafa y directora creativa: trayectoria y visión artística.", ["Retrato", "Trayectoria y filosofía", "Firma", "Enlace a Atelier"],
    mock(split("", col(lbl("La fundadora"), title("Lina Cuadrado", 44), txt("Fundadora · Fotógrafa · Empresaria · Directora creativa", 14, 500, "#000"), bars([520, 500, 520, 480, 500, 280]), txt("Firma de Lina", 16, 400, "#888"), lnk("Formación con Lina · Atelier"), gap=20), 640, 760, label="Retrato de Lina"), dir="row"))
add("El equipo", "Las personas que hacen posible cada experiencia.", ["Foto, nombre y rol de cada integrante"],
    mock(col(head("El equipo"), grid(4, *[card(360, "Foto integrante", title("Nombre", 16, 500), lbl("Rol")) for _ in range(4)]), gap=40), "padding:80px"))
add("Ubicación y cómo llegar", "Dónde está la casa y cómo planear el viaje desde otras ciudades.", ["Mapa", "Dirección (Sáchica, Boyacá)", "Tiempos desde Bogotá, Tunja y Villa de Leyva", "Recomendaciones de hospedaje y planes cercanos"],
    mock(row(img("Mapa", 520, style="width:640px;flex:none"), f1(lbl("Ubicación"), title("Sáchica · Boyacá", 36), txt("A pocos minutos de Villa de Leyva.", 15),
             *[row(txt(a, 14, 600, "#000", "width:200px"), txt(b, 14)) for a, b in [("Desde Bogotá", "Tiempo aprox."), ("Desde Tunja", "Tiempo aprox."), ("Desde Villa de Leyva", "Tiempo aprox.")]],
             lnk("Recomendaciones de viaje"), gap=16, style="justify-content:center"), gap=64), "padding:80px"))
add("Llamado a la acción", "Cierre que invita a reservar.", ["Título", "Botones: “Reservar una experiencia” y “Planifica tu visita”"],
    mock(col(title("Ven a vivirlo.", 40), row(btn("Reservar una experiencia", True), btn("Planifica tu visita"), gap=12), gap=24, style="align-items:center"), "padding:100px;background:#ebebeb"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 03 EXPERIENCIAS (índice)
# ==========================================================================
add = page("03", "experiencias", "Experiencias", "Índice de todas las experiencias fotográficas. Ayuda a la familia a ubicar su momento y explica cómo funcionan las modalidades.", "Fase 1")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Encabezado", "Título, frase corta y acceso al recomendador.", ["Título: Experiencias", "Frase: Diferentes maneras de vivir tu historia", "Botón al recomendador"],
    mock(col(lbl("Experiences · Vivir"), title("Experiencias fotográficas", 52), txt("Diferentes maneras de vivir tu historia.", 18, 400, "#444"), btn("¿No sabes cuál elegir? Encuentra tu experiencia"), gap=16, style="align-items:center"), "padding:72px 80px 56px"))
add("Las experiencias", "Las 6 experiencias principales, cada una lleva a su página de venta.", ["Foto real, nombre emocional y descriptivo", "Para quién es (ej. semanas de embarazo, edad del bebé)", "Precio “desde”", "Enlace a la página"],
    mock(grid(3, *[card(460, "Foto " + d, lbl(d), title(n, 22, 500), txt("Para quién es · desde $ 000.000", 13), lnk("Descubrir")) for n, d in exps], gap=24), "padding:40px 80px 80px"))
add("Celebraciones y temporada", "Espacio para bautizos, primeras comuniones y campañas de temporada.", ["2–3 tarjetas horizontales", "Nombre y enlace"],
    mock(grid(3, *[card(240, "Foto " + t, title(t, 18, 500), lnk("Ver más")) for t in ["Bautizos", "Primeras comuniones", "Campaña de temporada"]]), "padding:80px"))
mods = [("Esencial", "Una experiencia íntima, delicada y cuidadosamente dirigida.", "Por nuestro equipo creativo", ""), ("Vínculo", "Una experiencia que integra espacios, conexión y momentos compartidos.", "Por nuestro equipo creativo", ""), ("Legado", "Una historia construida desde la dirección artística y la mirada personal de Lina Cuadrado.", "Dirigida personalmente por Lina", "Experiencia de autor")]
add("Modalidades", "Explica las tres maneras de vivir una experiencia. Cada experiencia tiene sus propios planes, inclusiones y precios.", ["Título: Diferentes maneras de vivir tu historia", "Esencial, Vínculo y Legado (experiencia de autor)", "Quién la dirige", "Nota: inclusiones y precios cambian según la experiencia"],
    mock(col(title("Diferentes maneras de vivir tu historia", 36, 600, "text-align:center"),
             grid(3, *[f'<div class="box{" blk" if tag else ""}" style="display:flex;flex-direction:column;gap:14px;min-height:300px">{pill(tag) if tag else lbl("Modalidad")}{title(n, 30)}{txt(d, 15, 400, "#444")}{txt(who, 13, 500, "#000")}<div style="flex:1"></div>{lnk("Descubrir modalidad")}</div>' for n, d, who, tag in mods]),
             gap=40), "padding:80px"))
add("Regalar una experiencia", "Tarjeta regalo para baby showers, cumpleaños, Día de la Madre, Navidad o regalos empresariales.", ["Foto", "Título: Regalar una experiencia", "Botón a tarjetas regalo"],
    mock(split("", col(lbl("The Art of Giving"), title("Regalar una experiencia", 36), txt("Una experiencia específica o un valor para que la familia elija. Digital o física, con mensaje personalizado.", 15, 400, "#444", "max-width:460px"), btn("Regalar", True), gap=20), 640, 440, img_right=True, label="Foto tarjeta regalo / caja"), dir="row"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 04 EXPERIENCIA INDIVIDUAL — MATERNIDAD
# ==========================================================================
add = page("04", "experiencia-maternidad", "Experiencia individual · Maternidad", "Plantilla de la página de venta de cada experiencia (aquí, Maternidad). Reemplaza los catálogos en PDF: muestra modalidades, precios, inclusiones y permite reservar directamente. Es también la página a la que llegan las campañas de publicidad.", "Fase 1")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Hero de la experiencia", "Foto o video de una sesión real de maternidad con el nombre emocional y descriptivo.", ["Foto/video real", "La espera · Maternidad", "Frase corta", "Botones: “Ver modalidades” y “Consultar disponibilidad”"],
    mock(col(lbl("Foto o video real de maternidad", "color:#404040"), lbl("Experiences · Maternidad", "color:#000"), title("La espera", 64), txt("Frase corta que describe la experiencia.", 18, 400, "#333"), row(btn("Ver modalidades", True), btn("Consultar disponibilidad"), gap=12), gap=16), "height:720px;background:#bdbdbd;justify-content:flex-end;padding:80px"))
add("Introducción", "Texto emocional y descriptivo a la vez: qué es la experiencia, para quién es y cuándo hacerla. Importante para Google.", ["Título descriptivo (ej. Sesión de fotos de maternidad en Boyacá)", "2 párrafos", "Datos rápidos: mejor momento (semanas), duración, lugar"],
    mock(row(f1(title("Fotografía de maternidad en una casa creativa en Boyacá", 32, 600, "max-width:560px"), bars([560, 540, 560, 500, 540, 300]), gap=24),
             col(*[col(lbl(a), txt(b, 16, 500, "#000"), gap=6, style="border-top:1px solid #ccc;padding-top:16px") for a, b in [("Mejor momento", "Semanas 28 a 34"), ("Duración", "0 horas"), ("Lugar", "La casa · Sáchica")]], gap=20, style="width:360px"), gap=120), "padding:96px 80px"))
add("Galería", "Selección curada de fotos reales de maternidad, con sus proporciones originales. Nada de mosaicos infinitos.", ["6–8 fotos reales", "Ampliación al hacer clic"],
    mock(row(img("Foto", 640, style="flex:1.2"), col(img("Foto", 308), img("Foto", 308), gap=24, style="flex:1"), img("Foto", 640, style="flex:1"), gap=24), "padding:0 80px 80px"))
mod_rows = ["Precio", "Duración", "Participantes", "Fotógrafo responsable", "Espacios", "Cambios de vestuario", "Asesoría", "Fotografías incluidas", "Productos físicos", "Anticipo"]
add("Modalidades y precios", "Las tres modalidades de esta experiencia con toda la información para decidir. La de autor (Legado) se destaca.", ["Esencial, Vínculo, Legado", "Precio, duración, participantes, fotógrafo, espacios, vestuario, asesoría, fotos incluidas, productos físicos y anticipo", "Botón “Reservar esta modalidad”", "Enlace a condiciones"],
    mock(col(title("Diferentes maneras de vivir tu historia", 36, 600, "text-align:center"),
             grid(3, *[f'<div class="box{" blk" if tag else ""}" style="display:flex;flex-direction:column;gap:12px">{pill(tag) if tag else lbl("Modalidad")}{title(n, 28)}{txt(d, 14, 400, "#444")}{txt(who, 13, 500, "#000")}{title("$ 000.000", 22, 500)}'
                     + "".join(f'<div class="row" style="justify-content:space-between;border-top:1px solid #e0e0e0;padding-top:10px;font-size:13px"><span style="color:#666">{e(r)}</span><span style="color:#000">—</span></div>' for r in mod_rows[1:])
                     + f'{btn("Reservar esta modalidad", bool(tag), "margin-top:8px")}</div>' for n, d, who, tag in mods]),
             txt("Las modalidades, inclusiones y fotógrafos se configuran por experiencia. Ver condiciones de reserva.", 13, 400, "#666", "text-align:center"), gap=40), "padding:80px"))
add("Así se vive esta experiencia", "Los 4 momentos aplicados a maternidad (asesoría de vestuario, bienvenida, sesión, entrega).", ["4 pasos con foto y texto corto"],
    mock(grid(4, *[f1(img("Foto", 260), lbl(n), title(t, 18), txt(d, 14)) for n, t, d in steps]), "padding:80px"))
add("Testimonios de maternidad", "Historias de mamás que vivieron esta experiencia.", ["2–3 testimonios con foto y ciudad"],
    mock(col(head("Lo que vivieron otras familias"), grid(3, *[row(img("Foto", 120, style="width:100px;flex:none"), f1(lbl("Nombre · ciudad"), bars([220, 200, 150]), gap=10), gap=16) for _ in range(3)], gap=32), gap=32), "padding:80px"))
add("Complementa tu experiencia", "Venta cruzada relevante: productos y próximas etapas relacionadas con la maternidad.", ["Book personalizado", "Aroma de la Casa", "Experiencia newborn (siguiente etapa)"],
    mock(col(head("Complementa tu experiencia"), grid(3, *[card(320, "Foto " + a, lbl(b), title(a, 18, 500), lnk("Ver más")) for a, b in [("Book personalizado", "Maison"), ("Aroma de la Casa", "Maison"), ("Experiencia newborn", "Siguiente etapa")]]), gap=32), "padding:80px"))
add("Preguntas frecuentes de maternidad", "Las dudas reales que recibe el equipo, específicas de esta experiencia.", ["5–8 preguntas en acordeón", "Enlace a Concierge"],
    mock(row(col(title("Preguntas frecuentes", 32), txt("¿Tienes otra duda?", 14), lnk("Habla con Concierge"), gap=12, style="width:360px"), f1(*[acc(q) for q in ["¿En qué semana es mejor hacer la sesión?", "¿Puedo llevar a mi pareja e hijos?", "¿La casa tiene vestuario?", "¿Cómo funciona el anticipo y el saldo?", "¿Qué pasa si debo cambiar la fecha?"]], gap=0), gap=80), "padding:80px"))
add("Reserva", "Cierre con acceso directo al calendario de disponibilidad.", ["Título", "Botón “Consultar disponibilidad”", "Contacto con Concierge"],
    mock(col(title("Reserva tu experiencia de maternidad", 36), txt("Consulta fechas disponibles y asegura tu cupo con un anticipo en línea.", 15), row(btn("Consultar disponibilidad", True), btn("Hablar con Concierge"), gap=12), gap=20, style="align-items:center"), "padding:100px;background:#ebebeb"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 05 FLUJO DE RESERVA
# ==========================================================================
add = page("05", "reserva", "Flujo de reserva", "Funciona como la reserva de un hotel boutique: experiencia, modalidad, fecha, personalización, datos, condiciones y pago del anticipo, con confirmación automática. No exige crear cuenta antes de ver precios o disponibilidad.", "Fase 1")
step_names = ["Experiencia", "Modalidad", "Fecha", "Personaliza", "Tus datos", "Pago"]


def stepper(active):
    items = "".join(
        f'<div class="col f1" style="gap:8px"><div class="bar" style="height:3px;background:{"#000" if i <= active else "#d9d9d9"}"></div><span class="lbl" style="color:{"#000" if i == active else "#8c8c8c"}">{i + 1}. {e(n)}</span></div>'
        for i, n in enumerate(step_names))
    return f'<div class="row" style="gap:12px">{items}</div>'


def summary(extra=""):
    return f'<div class="box blk" style="width:380px;flex:none;display:flex;flex-direction:column;gap:14px">{lbl("Tu reserva")}{img("Foto experiencia", 160)}{title("La espera · Maternidad", 18, 600)}' + "".join(
        f'<div class="row" style="justify-content:space-between;font-size:13px"><span style="color:#666">{a}</span><span style="color:#000">{b}</span></div>' for a, b in [("Modalidad", "Vínculo"), ("Fecha", "—"), ("Participantes", "—")]) + f'<div class="hr"></div>{extra}</div>'


add("Encabezado de reserva", "Menú simplificado para no distraer durante la reserva, con acceso a ayuda.", ["Logo", "Volver", "Reserva segura", "Ayuda de Concierge"], mock(checkout_header()))
add("Pasos 1 y 2 · Experiencia y modalidad", "Si el cliente llega desde una página de experiencia, estos pasos ya vienen seleccionados. Se pueden cambiar.", ["Indicador de progreso", "Experiencia elegida", "Selector de modalidad con precio e inclusiones"],
    mock(col(stepper(1), row(f1(title("Elige tu modalidad", 28), grid(3, *[f'<div class="box{" blk" if i == 1 else ""}" style="display:flex;flex-direction:column;gap:10px">{title(n, 22)}{txt(d, 13)}{title("$ 000.000", 18, 500)}{lnk("Ver inclusiones")}</div>' for i, (n, d, _, _) in enumerate(mods)], gap=16), gap=24), summary(), gap=48), gap=40), "padding:56px 80px"))
cal = "".join(f'<div style="height:52px;border:1px solid {"#000" if d == 17 else "#e0e0e0"};background:{"#000" if d == 17 else ("#f5f5f5" if d % 6 == 0 else "#fff")};color:{"#fff" if d == 17 else ("#bbb" if d % 6 == 0 else "#000")};font-size:13px;display:flex;align-items:center;justify-content:center">{d}</div>' for d in range(1, 32))
add("Paso 3 · Fecha y horario", "Disponibilidad real desde una agenda única (sin reservas duplicadas). Para newborn se reserva un cupo alrededor de la fecha probable de parto y se confirma el día después del nacimiento.", ["Calendario con días disponibles / no disponibles", "Horarios del día elegido", "Nota especial para newborn (fecha probable de parto)", "Resumen lateral de la reserva"],
    mock(col(stepper(2), row(f1(title("Elige fecha y horario", 28), row(f1(row(txt("‹", 16, 500, "#000"), txt("Mes 2027", 16, 600, "#000"), txt("›", 16, 500, "#000"), style="justify-content:space-between"), grid(7, cal, gap=6), gap=16),
                                                              col(lbl("Horarios disponibles"), *[chip(h, i == 1) for i, h in enumerate(["9:00 a. m.", "11:00 a. m.", "2:00 p. m."])], txt("Newborn: reservamos alrededor de tu fecha probable de parto y confirmamos el día cuando nazca tu bebé.", 12, 400, "#666", "max-width:220px;margin-top:12px"), gap=10, style="width:240px"), gap=40), gap=24), summary(), gap=48), gap=40), "padding:56px 80px"))
add("Paso 4 · Personaliza tu experiencia", "Participantes, preferencias y adicionales.", ["Número de adultos, niños y mascotas", "Preferencias (estilo, espacios, vestuario)", "Adicionales con precio (ej. book, cambio extra de vestuario)"],
    mock(col(stepper(3), row(f1(title("Personaliza tu experiencia", 28),
                                 grid(3, *[col(lbl(a), row(chip("−"), txt("0", 16, 600, "#000", "padding:0 12px"), chip("+"), gap=0, style="align-items:center"), gap=10) for a in ["Adultos", "Niños", "Mascotas"]]),
                                 lbl("Preferencias"), field("Cuéntanos sobre tu familia y lo que imaginas", 100),
                                 lbl("Adicionales"), *[row(f'<div style="width:18px;height:18px;border:1px solid #000"></div>', txt(a, 14, 500, "#000", "flex:1"), txt("$ 000.000", 14), gap=14, style="align-items:center;border-top:1px solid #e0e0e0;padding-top:14px") for a in ["Book personalizado", "Cambio de vestuario adicional", "Aroma de la Casa"]],
                                 gap=16), summary(), gap=48), gap=40), "padding:56px 80px"))
add("Paso 5 · Tus datos y condiciones", "Solo aquí se piden los datos. Se puede continuar como invitado o iniciar sesión. El cliente acepta las condiciones de reserva antes de pagar.", ["Nombre, correo, teléfono/WhatsApp, ciudad", "Semanas de embarazo o edad del bebé (según la experiencia)", "Aceptación de condiciones y política de datos", "Opción de crear cuenta en Mi universo"],
    mock(col(stepper(4), row(f1(title("Tus datos", 28), grid(2, *[field(f) for f in ["Nombre completo", "Correo electrónico", "Teléfono / WhatsApp", "Ciudad de origen", "Semanas de embarazo / edad del bebé", "¿Cómo nos conociste?"]], gap=16),
                                 row(f'<div style="width:18px;height:18px;border:1px solid #000;flex:none"></div>', txt("Acepto las condiciones de reserva, cancelación y la política de tratamiento de datos.", 13, 400, "#333"), gap=12, style="align-items:center"),
                                 txt("¿Ya tienes cuenta? Inicia sesión · Puedes continuar como invitado", 13), gap=18), summary(), gap=48), gap=40), "padding:56px 80px"))
add("Paso 6 · Pago del anticipo", "Muestra claramente el valor total, el anticipo y el saldo pendiente antes de pagar. El porcentaje de anticipo lo define el estudio. Pago a través de pasarela segura (Wompi u otra).", ["Valor total, impuestos, descuentos", "Anticipo de reserva y saldo pendiente", "Botón “Continuar al pago seguro”", "Logos de medios de pago"],
    mock(col(stepper(5), row(f1(lbl("Reserva privada"), title("Tu próxima experiencia", 32),
                                 *[row(txt(a, 15, 400, "#444"), txt(b, 15, 600, "#000"), style="justify-content:space-between;border-top:1px solid #e0e0e0;padding-top:14px") for a, b in [("Modalidad", "Modalidad de ejemplo"), ("Fecha de preferencia", "—"), ("Valor total", "$ 550.000"), ("Saldo pendiente", "$ 385.000")]],
                                 row(txt("Anticipo de reserva (30 %)", 18, 600, "#000"), title("$ 165.000", 28), style="justify-content:space-between;align-items:center;border-top:1px solid #000;padding-top:18px"),
                                 btn("Continuar al pago seguro", True), txt("Pago procesado por la pasarela. No guardamos datos de tarjetas.  Tarjetas · PSE · Nequi", 12), gap=16, style="max-width:640px"), summary(), gap=48), gap=40), "padding:56px 80px"))
add("Confirmación", "Confirmación automática verificada por la pasarela (no depende de que el cliente vuelva a la página). Se envía también por correo y WhatsApp.", ["Código de reserva", "Comprobante del anticipo", "Saldo pendiente y fecha límite", "Próximos pasos (guía de preparación)", "Botón “Ir a Mi universo”"],
    mock(col(lbl("Reserva confirmada"), title("Te esperamos en la casa.", 44), txt("Código de reserva: LC-0000", 16, 600, "#000"),
             row(*[f'<div class="box" style="flex:1;display:flex;flex-direction:column;gap:8px">{lbl(a)}{txt(b, 15, 500, "#000")}</div>' for a, b in [("Comprobante", "Anticipo pagado · $ 165.000"), ("Saldo pendiente", "$ 385.000 · antes del día"), ("Próximo paso", "Guía de vestuario y preparación")]], gap=16, style="width:100%;max-width:1000px"),
             row(btn("Ir a Mi universo", True), btn("Descargar comprobante"), gap=12), gap=20, style="align-items:center"), "padding:100px 80px"))

# ==========================================================================
# 06 ATELIER
# ==========================================================================
add = page("06", "atelier", "Atelier — Formación", "La división de formación para fotógrafos, emprendedores, estudios y profesionales creativos. No debe sentirse como una academia: es un espacio de conocimiento especializado, encuentros creativos y acompañamiento. Referente de catálogo: tienda de Rise by Creatives.", "Fase 2")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Hero de Atelier", "Presentación editorial de Atelier.", ["Antetítulo: ATELIER · CREAR", "Título: Compartir una manera diferente de crear.", "Texto corto", "Botones: “Ver formaciones” y “Agendar mentoría”"],
    mock(row(f1(lbl("Atelier · Crear"), title("Compartir una manera diferente de crear.", 48, 600, "max-width:560px"), txt("Formación, mentorías y recursos para fotógrafos y profesionales que desean construir proyectos con identidad propia.", 16, 400, "#444", "max-width:500px"), row(btn("Ver formaciones", True), btn("Agendar mentoría"), gap=12), gap=24, style="padding:96px;justify-content:center"),
             img("Foto editorial · Lina enseñando", 720, style="width:680px;flex:none"), gap=0)))
add("Para quién es", "Deja claro el público de Atelier, para no confundirlo con el de familias.", ["Fotógrafos", "Emprendedores creativos", "Estudios fotográficos", "Profesionales creativos"],
    mock(col(title("Para quién es Atelier", 32, 600, "text-align:center"), grid(4, *[col(img("Ícono", 72, style="width:72px"), title(t, 18), txt("Texto corto.", 14), gap=12, style="align-items:center") for t in ["Fotógrafos", "Emprendedores", "Estudios fotográficos", "Profesionales creativos"]]), gap=40), "padding:80px"))
lines = [("Guías digitales", "Compra y descarga inmediata."), ("Mentorías privadas", "Reserva, horario y pago en línea."), ("Asesorías creativas", "Contratación directa o propuesta personalizada."), ("Cursos digitales", "Pago y acceso automático."), ("Workshops presenciales", "Fechas y cupos limitados en la casa.")]
add("Líneas de formación", "Las 5 maneras de aprender con Lina y cómo se compra cada una.", ["Guías digitales", "Mentorías privadas", "Asesorías creativas", "Cursos digitales", "Workshops presenciales"],
    mock(col(head("Maneras de crear con nosotros"), grid(5, *[card(280, "Foto " + t, title(t, 17, 600), txt(d, 13), lnk("Ver")) for t, d in lines], gap=16), gap=32), "padding:80px"))
add("Formación destacada", "El programa o workshop más importante del momento.", ["Portada o video", "Nombre, modalidad, duración, fechas y precio", "Botones: “Inscribirme” y “Ver programa”"],
    mock(row(img("Portada del programa destacado", 480, style="width:760px;flex:none"), f1(lbl("Formación destacada"), title("El arte de crear experiencias", 36), txt("Formación digital · Material complementario · Por Lina Cuadrado", 14, 500, "#000"), bars([440, 420, 300]), row(btn("Inscribirme", True), btn("Ver programa"), gap=12), gap=18, style="justify-content:center"), gap=56), "padding:80px"))
add("Catálogo", "Todos los productos de Atelier con filtros por tipo, como la tienda de Rise by Creatives. Estados reales: “Cupos limitados” o “Agotado” (sin escasez falsa).", ["Filtros: Todos, Guías, Mentorías, Asesorías, Cursos, Workshops", "Portada, nombre, tipo y precio", "Estados: cupos limitados / agotado", "Guardar en favoritos"],
    mock(col(head("Todas las formaciones"), row(*[chip(c, i == 0) for i, c in enumerate(["Todos", "Guías", "Mentorías", "Asesorías", "Cursos", "Workshops"])], gap=8),
             grid(4, *[card(300, "Portada", lbl(tp), title("Nombre de la formación", 16, 500), pill("Agotado") if i == 5 else (pill("Cupos limitados") if i == 2 else txt("$ 000.000", 13))) for i, tp in enumerate(["Guía", "Curso", "Workshop", "Mentoría", "Guía", "Workshop", "Curso", "Asesoría"])], gap=24),
             gap=28), "padding:80px"))
add("Lina como mentora", "Respaldo: por qué aprender con Lina (trayectoria, marcas, alumnos).", ["Retrato", "Trayectoria resumida", "Cifras reales (años, alumnos, workshops)"],
    mock(split("", col(lbl("Tu mentora"), title("Lina Cuadrado", 40), bars([500, 480, 500, 300]), row(*[col(title("00", 32), lbl(t), gap=4) for t in ["Años de experiencia", "Fotógrafos formados", "Workshops"]], gap=48), gap=22), 600, 600, label="Retrato de Lina"), dir="row"))
add("Testimonios de fotógrafos", "Opiniones de alumnos y mentorados.", ["3 testimonios con foto, nombre y ciudad"],
    mock(col(head("Lo que dicen quienes han creado con nosotros"), grid(3, *[row(img("Foto", 120, style="width:100px;flex:none"), f1(lbl("Nombre · fotógrafa · ciudad"), bars([220, 200, 150]), gap=10), gap=16) for _ in range(3)], gap=32), gap=32), "padding:80px"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 07 PÁGINA DE CURSO / MENTORÍA
# ==========================================================================
add = page("07", "atelier-curso", "Atelier · Página de curso o mentoría", "Plantilla para cada curso, guía, mentoría o workshop. Debe tener todo lo necesario para decidir y comprar. En cursos grabados se puede incluir una clase de muestra; en mentorías se muestra la disponibilidad para agendar.", "Fase 2")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Presentación editorial", "Hero del curso con su promesa principal.", ["Antetítulo: ATELIER · FORMACIÓN CREATIVA", "Título: El arte de crear experiencias.", "Subtítulo", "Datos: Formación digital · Material complementario · Por Lina Cuadrado", "Botón “Descubrir formación”"],
    mock(row(f1(lbl("Atelier · Formación creativa"), title("El arte de crear experiencias.", 48, 600, "max-width:560px"), txt("Una formación para fotógrafos que desean construir una marca con identidad y transformar la manera en que sus clientes viven la fotografía.", 16, 400, "#444", "max-width:520px"),
                row(*[chip(c) for c in ["Formación digital", "Material complementario", "Por Lina Cuadrado"]], gap=8, style="flex-wrap:wrap"), btn("Descubrir formación", True), gap=22, style="padding:96px;justify-content:center"),
             img("Portada / video del curso", 680, style="width:640px;flex:none"), gap=0)))
add("Descripción y público", "Qué es el programa y para quién es.", ["Descripción del programa", "Público objetivo"],
    mock(row(f1(title("Sobre el programa", 28), bars([540, 520, 540, 300]), gap=20), f1(title("Para quién es", 28), *[txt("— " + t, 15, 400, "#333") for t in ["Fotógrafos que quieren una marca propia", "Estudios que buscan diferenciarse", "Creativos que inician su proyecto"]], gap=14), gap=96), "padding:80px"))
add("Objetivos de aprendizaje", "Lo que el alumno logrará al terminar.", ["4–6 objetivos concretos"],
    mock(col(title("Lo que vas a lograr", 28), grid(3, *[col(title(f"0{i + 1}", 22, 500), bars([300, 240]), gap=12, style="border-top:1px solid #000;padding-top:16px") for i in range(6)], gap=32), gap=32), "padding:80px"))
add("Temario y clase de muestra", "Módulos en acordeón y, para cursos grabados, una clase de muestra gratuita.", ["Módulos con lecciones", "Duración de cada módulo", "Video de clase de muestra"],
    mock(row(f1(title("Temario", 28), *[acc(f"Módulo {i} · Nombre del módulo   ·   0 lecciones") for i in range(1, 7)], gap=0), f1(img("Clase de muestra · video", 360, True), lnk("Ver clase de muestra"), gap=12), gap=64), "padding:80px"))
add("Metodología, duración y materiales", "Cómo funciona el programa.", ["Metodología", "Duración", "Materiales incluidos", "Acceso (tiempo de acceso al contenido)"],
    mock(grid(4, *[col(img("Ícono", 64, style="width:64px"), lbl(a), txt(b, 15, 500, "#000"), gap=10) for a, b in [("Metodología", "Clases grabadas + ejercicios"), ("Duración", "0 semanas"), ("Materiales", "Guías y plantillas"), ("Acceso", "Desde Mi universo")]]), "padding:80px"))
add("Inversión", "Precio y compra. Para mentorías, este bloque muestra el calendario de disponibilidad para agendar directamente.", ["Precio e impuestos", "Qué incluye", "Botón “Comprar” / “Agendar mentoría”", "Variante mentoría: calendario + horarios"],
    mock(row(f'<div class="box blk" style="flex:1;display:flex;flex-direction:column;gap:14px">{lbl("Curso digital")}{title("$ 000.000", 40)}{bars([320, 300, 260])}{btn("Comprar", True)}{txt("Acceso inmediato en Mi universo tras confirmar el pago.", 12)}</div>',
             f'<div class="box" style="flex:1;display:flex;flex-direction:column;gap:14px">{lbl("Variante · mentoría privada")}{title("Agenda tu mentoría", 24)}{grid(7, *[f"<div style=\"height:40px;border:1px solid #e0e0e0;font-size:12px;display:flex;align-items:center;justify-content:center\">{d}</div>" for d in range(1, 15)], gap=6)}{row(*[chip(h, i == 0) for i, h in enumerate(["9:00", "11:00", "3:00"])], gap=8)}{btn("Agendar y pagar")}</div>', gap=32), "padding:80px"))
add("Testimonios", "Opiniones de quienes tomaron este curso.", ["2–3 testimonios"],
    mock(grid(3, *[f1(lbl("Nombre · ciudad"), bars([300, 280, 200]), gap=12, style="border-top:1px solid #ccc;padding-top:20px") for _ in range(3)], gap=32), "padding:80px"))
add("Preguntas frecuentes", "Dudas específicas del curso.", ["Acordeón de preguntas"],
    mock(row(title("Preguntas frecuentes", 32, 600, "width:360px"), f1(*[acc(q) for q in ["¿Cuánto tiempo tengo acceso?", "¿Necesito experiencia previa?", "¿Cómo accedo al material?", "¿Hay certificado?"]], gap=0), gap=80), "padding:80px"))
add("Siguiente paso", "Recomendación del siguiente producto del recorrido de fotógrafos (guía → curso → mentoría → workshop).", ["2–3 formaciones relacionadas"],
    mock(col(head("Continúa creando"), grid(3, *[card(260, "Portada", lbl(t), title("Nombre", 16, 500)) for t in ["Mentoría privada", "Workshop presencial", "Guía digital"]]), gap=32), "padding:80px"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 08 MAISON
# ==========================================================================
add = page("08", "maison", "Maison — Boutique", "La boutique de la casa: objetos personalizados, productos fotográficos, aromas y colecciones de estilo de vida. Pocas piezas, bien presentadas, con narrativa y fotos de producto de alta calidad.", "Fase 2")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Hero de Maison", "Presentación editorial de la boutique.", ["Antetítulo: MAISON · CONSERVAR", "Título: Un pedacito de nuestra casa en la tuya.", "Botón “Ver colecciones”"],
    mock(col(lbl("Foto editorial de objetos en la casa", "color:#404040"), lbl("Maison · Conservar", "color:#000"), title("Un pedacito de nuestra casa en la tuya.", 52, 600, "max-width:820px"), btn("Ver colecciones", True), gap=16), "height:680px;background:#bdbdbd;justify-content:flex-end;padding:80px"))
cats = [("Books & Albums", "Fotolibros, álbumes de lino y libros personalizados."), ("Wall Collection", "Cuadros, retablos, ampliaciones y composiciones."), ("Home Fragrances", "Ambientadores, difusores y aromas exclusivos."), ("Memory Objects", "Cajas de recuerdos, cubos y objetos personalizados."), ("The Art of Giving", "Tarjetas regalo, cajas especiales y obsequios."), ("Seasonal Collections", "Ediciones limitadas y de temporada.")]
add("Categorías", "Las 6 categorías de la boutique (se pueden sumar más en el futuro).", ["Foto, nombre y descripción corta de cada categoría"],
    mock(grid(3, *[card(360, "Foto " + n, title(n, 20, 500), txt(d, 13), lnk("Explorar")) for n, d in cats], gap=24), "padding:80px"))
add("Colección destacada", "Bloque editorial que cuenta la historia de una colección antes de mostrar los productos.", ["Foto editorial", "Nombre y narrativa de la colección", "Botón a la colección"],
    mock(split("", col(lbl("Colección destacada"), title("Nombre de la colección", 40), bars([480, 460, 470, 300]), btn("Descubrir la colección"), gap=22), 720, 640, label="Foto editorial de la colección"), dir="row"))
add("Piezas de la colección", "Productos de la colección destacada.", ["Foto, nombre, precio desde", "Indicador “Personalizable” o “Hecho bajo pedido”"],
    mock(col(head("Piezas de la colección", "Ver todo"), grid(4, *[card(400, "Foto producto", title("Nombre del producto", 15, 500), txt("Desde $ 000.000", 13), pill("Personalizable") if i % 2 == 0 else lbl("Disponible")) for i in range(4)]), gap=32), "padding:80px"))
add("Crea tu cuadro", "Acceso directo al personalizador. Permite comprar a clientes que nunca han visitado la casa, cargando sus propias fotos.", ["Título: Crea tu cuadro", "Pasos: formato, acabado, fotografía", "Botón “Empezar”"],
    mock(row(f1(lbl("Maison · Wall Collection"), title("Crea tu cuadro", 40), *[txt(f"{i}. {t}", 16, 500, "#000") for i, t in [(1, "Elige el formato"), (2, "Elige el acabado"), (3, "Sube tu fotografía o elige de tu galería")]], btn("Empezar", True), gap=18, style="justify-content:center"), img("Vista previa del cuadro en una pared", 520, style="width:640px;flex:none"), gap=64), "padding:80px"))
add("Regalar una experiencia", "Tarjetas regalo: una experiencia específica o un valor, con mensaje, en presentación digital o física.", ["Foto", "Explicación corta", "Botón “Regalar”"],
    mock(split("", col(lbl("The Art of Giving"), title("Regalar una experiencia", 36), txt("Para baby showers, cumpleaños, Día de la Madre, Navidad o regalos empresariales.", 15, 400, "#444", "max-width:460px"), btn("Regalar", True), gap=20), 640, 420, img_right=True, label="Foto tarjeta / caja de regalo"), dir="row"))
add("Hecho a mano", "Cómo se elaboran las piezas: materiales, oficio y cuidado.", ["3 pasos del proceso con foto"],
    mock(col(title("Elaborado especialmente para ti", 32, 600, "text-align:center"), grid(3, *[f1(img("Foto proceso", 300), title(t, 18), txt("Texto corto.", 14)) for t in ["Diseño y personalización", "Elaboración artesanal", "Control de calidad y empaque"]]), gap=40), "padding:80px"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 09 PRODUCTO MAISON
# ==========================================================================
add = page("09", "maison-producto", "Maison · Detalle de producto", "Plantilla de cada producto (ejemplo: The Heritage Book). Incluye galería, información completa, opciones de personalización con vista previa y el seguimiento del pedido personalizado.", "Fase 2–3")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Galería + información", "Fotos generales y de detalle a la izquierda; a la derecha todo lo necesario para decidir, con la información larga en acordeones.", ["Ruta: MAISON · BOOKS & ALBUMS", "Nombre y frase (The Heritage Book · Un lugar para conservar las historias…)", "Precio y disponibilidad", "Características: encuadernación en lino · personalización de portada · bajo pedido", "Opciones: tamaño, color de lino, texto de portada", "Tiempo de elaboración", "Botón “Personalizar mi book”", "Acordeones: descripción, materiales y dimensiones, envío, cuidado"],
    mock(row(col(row(img("Foto 1", 500, style="flex:1"), img("Foto 2", 500, style="flex:1"), gap=12), row(img("Detalle", 500, style="flex:1"), img("Detalle", 500, style="flex:1"), gap=12), gap=12, style="width:760px;flex:none"),
             f1(txt("Maison · Books & Albums", 12, 500, "#888", "letter-spacing:.1em;text-transform:uppercase"), title("The Heritage Book", 34), txt("Un lugar para conservar las historias que queremos volver a vivir.", 16, 400, "#444"), title("$ 000.000", 20, 500),
                row(*[chip(c) for c in ["Encuadernación en lino", "Portada personalizada", "Bajo pedido"]], gap=8, style="flex-wrap:wrap"),
                lbl("Tamaño"), row(*[chip(c, i == 0) for i, c in enumerate(["20 × 20", "25 × 25", "30 × 30"])], gap=8),
                lbl("Color de lino"), row(*[circle(28, s) for s in ["#efefef", "#cfcfcf", "#9a9a9a", "#4d4d4d"]], gap=10),
                lbl("Texto de portada"), field("Nombre o fecha"),
                txt("Tiempo de elaboración: 00 días hábiles", 13), btn("Personalizar mi book", True, "width:100%"), txt("Elaborado especialmente para ti.", 12),
                acc("Descripción"), acc("Materiales, dimensiones y acabados"), acc("Envío y tiempos de entrega"), acc("Recomendaciones de cuidado"), gap=14), gap=56), "padding:40px 80px 80px"))
add("Personalizador con vista previa", "El cliente arma su producto y ve cómo queda antes de comprar. En productos fotográficos valida la resolución, avisa de recortes y pide aprobar el diseño.", ["Formato, acabado, origen de la fotografía", "Subir fotos o elegir de su galería privada", "Vista previa en vivo", "Aviso de resolución / recorte", "Resumen “Tu selección” y precio", "Aprobación del diseño"],
    mock(row(f1(lbl("Maison · Wall Collection"), title("Crea tu cuadro", 32),
                *[col(lbl(a), row(*[chip(o, i == 0) for i, o in enumerate(opts)], gap=8, style="flex-wrap:wrap"), gap=10) for a, opts in [("Formato", ["20 × 25 cm", "30 × 40 cm", "50 × 70 cm"]), ("Acabado", ["Madera natural", "Negro", "Blanco"]), ("Origen de la fotografía", ["Mi galería privada", "Subir fotografía"])]],
                gap=24, style="max-width:480px"),
             col(img("Vista previa en vivo", 460, True), txt("⚠ Aviso: la resolución de la foto es baja para este tamaño / posible recorte", 12, 500, "#000", "border:1px solid #000;padding:10px"), gap=12, style="flex:1.2"),
             f'<div class="box blk" style="width:300px;flex:none;display:flex;flex-direction:column;gap:12px">{lbl("Tu selección")}{txt("20 × 25 cm · Madera natural", 15, 500, "#000")}{title("$ 000.000", 24)}{btn("Aprobar diseño y comprar", True)}</div>', gap=40), "padding:80px"))
track = ["Pedido recibido", "Pago confirmado", "Diseño y personalización", "Aprobación del cliente", "En elaboración", "Control de calidad", "Despachado", "Entregado"]
add("Cómo funciona tu pedido personalizado", "Explica los estados del pedido para generar confianza (el cliente recibe notificaciones en cada cambio).", ["Línea de tiempo con los 8 estados del pedido"],
    mock(col(title("Así se elabora tu pedido", 28), row(*[col(f'<div class="circ" style="width:18px;height:18px;background:{"#000" if i < 3 else "#fff"};border:1px solid #000"></div>', txt(t, 12, 500, "#000"), gap=10, style="flex:1") for i, t in enumerate(track)], gap=12, style="border-top:1px solid #000;padding-top:0"), gap=32), "padding:80px"))
add("Más piezas de la colección", "Productos de la misma colección.", ["4 productos"],
    mock(col(head("Más piezas de la colección"), grid(4, *[card(360, "Foto producto", title("Nombre", 15, 500), txt("Desde $ 000.000", 13)) for _ in range(4)]), gap=32), "padding:80px"))
add("Complementa", "Productos complementarios (ej. Aroma de la Casa, caja de recuerdos).", ["3 productos complementarios"],
    mock(col(head("Complementa tu pieza"), grid(3, *[card(280, "Foto", lbl(c), title(n, 16, 500)) for c, n in [("Home Fragrances", "Aroma de la Casa"), ("Memory Objects", "Caja de recuerdos"), ("The Art of Giving", "Tarjeta regalo")]]), gap=32), "padding:80px"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 10 CONCIERGE
# ==========================================================================
add = page("10", "concierge", "Concierge — Planifica tu visita", "La atención personalizada llevada a lo digital: recomendador de experiencias, asesora virtual, preguntas frecuentes, planificación del viaje y canales de contacto.", "Fase 1 (recomendador y FAQ) · Fase 3 (asesora virtual)")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Encabezado", "Bienvenida al Concierge.", ["Título", "Accesos rápidos: Recomendador · Preguntas · Planifica tu visita · Contacto"],
    mock(col(lbl("Concierge · Casa Creativa"), title("¿En qué podemos acompañarte?", 48), row(*[chip(c, i == 0) for i, c in enumerate(["Encuentra tu experiencia", "Preguntas frecuentes", "Planifica tu visita", "Contacto"])], gap=8), gap=18, style="align-items:center"), "padding:72px 80px 56px"))
add("Recomendador de experiencias", "Encuentra la experiencia ideal sin leer todos los planes. 3–5 preguntas con reglas configurables (edad del bebé, semanas de embarazo, presupuesto, participantes, disponibilidad).", ["Pregunta 1: ¿Qué momento deseas conservar?", "Pregunta 2: ¿Qué tipo de experiencia imaginas?", "Pregunta 3: ¿Quién te gustaría que dirigiera tu experiencia?", "Resultado: experiencia + modalidad recomendada + botón reservar"],
    mock(row(f1(lbl("Pregunta 1 de 3"), '<div class="bar" style="height:3px;width:100%;background:#d9d9d9"><div style="width:33%;height:3px;background:#000"></div></div>', title("Cada familia tiene una historia diferente.", 32), txt("¿Qué momento deseas conservar?", 18, 500, "#000"),
                grid(3, *[f'<div class="box{" blk" if i == 0 else ""}" style="display:flex;flex-direction:column;gap:8px">{img("Foto", 120)}{txt(t, 14, 500, "#000")}</div>' for i, t in enumerate(["La espera", "Los primeros días", "Su primer año", "Crecer juntos", "Pequeñas aventuras", "Nuestro tiempo"])], gap=12),
                row(txt("‹ Atrás", 13, 500, "#000"), btn("Siguiente", True), style="justify-content:space-between;align-items:center"), gap=20),
             f'<div class="box" style="width:380px;flex:none;display:flex;flex-direction:column;gap:12px">{lbl("Resultado · ejemplo")}{img("Foto experiencia", 180)}{title("Nuestro tiempo · Familia", 18)}{txt("Modalidad recomendada: Vínculo", 14, 500, "#000")}{txt("Por qué te la recomendamos…", 13)}{btn("Reservar", True)}{lnk("Ver otras opciones")}</div>', gap=48), "padding:80px"))
chat_opts = ["Quiero conocer las experiencias de maternidad.", "Quiero consultar fechas disponibles.", "Me interesa una mentoría con Lina.", "Quiero comprar un book personalizado.", "Tengo dudas sobre mi reserva o pedido."]
add("Concierge de la Casa (asesora virtual)", "Asistente que responde sobre las tres divisiones con información aprobada (no inventa precios ni fechas) y pasa la conversación a una persona del equipo cuando hace falta. También aparece como burbuja flotante en todo el sitio.", ["Mensaje de bienvenida", "Opciones rápidas", "Campo para escribir", "Transferir a una persona del equipo"],
    mock(row(f1(lbl("Asistencia personalizada"), title("Concierge de la Casa", 36), txt("Una extensión digital de nuestra atención personalizada. Disponible en todo el sitio.", 15, 400, "#444", "max-width:440px"), gap=16, style="justify-content:center"),
             f'<div class="box blk" style="width:520px;flex:none;display:flex;flex-direction:column;gap:12px">{row(circle(36, "#000", "#000"), col(txt("Concierge de la Casa", 14, 600, "#000"), txt("Asistencia personalizada", 12), gap=2), gap=12, style="align-items:center")}<div class="hr"></div>{txt("Bienvenida a nuestra casa creativa. ¿En qué podemos acompañarte hoy?", 14, 400, "#000", "background:#f0f0f0;padding:14px")}'
             + "".join(f'<div style="border:1px solid #000;padding:10px 14px;font-size:13px;color:#000">{e(o)}</div>' for o in chat_opts) + f'{row(field("Escribe tu mensaje", style="flex:1"), btn("Enviar", True), gap=0)}{lnk("Hablar con una persona del equipo")}</div>', gap=64), "padding:80px"))
add("Preguntas frecuentes", "Organizadas por categoría. Las mismas preguntas aparecen dentro de cada página comercial.", ["Pestañas: Experiencias, Reservas y pagos, Atelier, Maison, Envíos, La visita", "Acordeón de preguntas"],
    mock(col(title("Todo lo que necesitas saber", 32, 600, "text-align:center"), row(*[chip(c, i == 0) for i, c in enumerate(["Experiencias", "Reservas y pagos", "Atelier", "Maison", "Envíos", "La visita"])], gap=8, style="justify-content:center"),
             col(*[acc(q) for q in ["¿Con cuánta anticipación debo reservar?", "¿Cómo funciona el anticipo y el saldo?", "¿Puedo cambiar la fecha de mi experiencia?", "¿Qué incluye cada modalidad?", "¿Cuándo recibo mis fotografías?", "¿Puedo regalar una experiencia?"]], gap=0, style="max-width:900px;width:100%;margin:0 auto"), gap=28), "padding:80px"))
add("Planifica tu visita", "Todo para organizar el viaje hasta Sáchica.", ["Mapa y dirección", "Cómo llegar desde otras ciudades", "Dónde hospedarse", "Qué hacer en Villa de Leyva y alrededores", "Qué llevar el día de la experiencia"],
    mock(col(head("Planifica tu visita"), row(img("Mapa", 440, style="width:560px;flex:none"), grid(2, *[col(img("Foto", 140), title(t, 16), txt("Texto corto.", 13), gap=8) for t in ["Cómo llegar", "Dónde hospedarte", "Qué hacer cerca", "Qué llevar"]], gap=24, style="flex:1"), gap=48), gap=32), "padding:80px"))
add("Canales de atención", "Contacto directo con el equipo.", ["WhatsApp", "Correo", "Horario de atención", "Asesoría personalizada (agendar llamada)"],
    mock(grid(4, *[f'<div class="box" style="display:flex;flex-direction:column;gap:10px">{title(a, 16)}{txt(b, 14)}{lnk(c)}</div>' for a, b, c in [("WhatsApp", "+57 000 000 0000", "Escribir"), ("Correo", "hola@dominio.com", "Enviar correo"), ("Horario", "Lunes a sábado", "Ver horarios"), ("Asesoría", "Llamada o videollamada", "Agendar")]], gap=24), "padding:80px"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 11 JOURNAL
# ==========================================================================
add = page("11", "journal", "Journal — La revista de la casa", "Revista editorial (no un blog genérico) para posicionarse en Google, atraer nuevos públicos y llevar lectores a experiencias, cursos y productos relacionados.", "Fase 1")
add("Menú", "Igual en todas las páginas.", NAV_NOTE, m_nav())
add("Encabezado y categorías", "Título y filtros por tema.", ["Título: Journal · La revista de la casa", "Categorías: Maternidad, Infancia, Destino, Estilo, Atelier, Maison"],
    mock(col(title("Journal", 56), txt("La revista de la casa.", 18, 400, "#444"), row(*[chip(c, i == 0) for i, c in enumerate(["Todo", "Maternidad", "Infancia", "Destino", "Estilo", "Atelier", "Maison"])], gap=8), gap=16, style="align-items:center"), "padding:72px 80px 48px"))
add("Artículo destacado", "El artículo principal del momento, en grande.", ["Foto", "Categoría y fecha", "Título", "Extracto", "Enlace “Leer”"],
    mock(row(img("Foto del artículo", 500, style="width:780px;flex:none"), f1(lbl("Maternidad · 00 mes 2027"), title("El mejor momento para fotografiar tu embarazo.", 36, 600, "max-width:460px"), bars([440, 420, 300]), lnk("Leer artículo"), gap=18, style="justify-content:center"), gap=56), "padding:0 80px 80px"))
jarts = [("Infancia", "Cómo preparar la primera experiencia de tu bebé."), ("Destino", "Un fin de semana en familia cerca de Villa de Leyva."), ("Estilo", "Cómo elegir el vestuario para tus fotografías familiares."), ("Atelier", "Cómo construir una marca fotográfica con identidad."), ("Maison", "Objetos que convierten una casa en un hogar."), ("Maternidad", "Título del artículo.")]
add("Artículos", "Grilla editorial en 3 columnas.", ["Foto, categoría, título y fecha", "Cargar más"],
    mock(col(grid(3, *[card(300, "Foto", lbl(c), title(t, 18, 500), txt("00 mes 2027", 12)) for c, t in jarts], gap=32), btn("Cargar más"), gap=48, style="align-items:center"), "padding:80px"))
add("Plantilla de artículo (resumen)", "Cada artículo termina llevando al lector a la experiencia, curso o producto relacionado.", ["Título, autor, fecha", "Cuerpo editorial con fotos", "Bloque final: experiencia/curso/producto relacionado", "Compartir en redes"],
    mock(row(f1(lbl("Plantilla de artículo"), title("Título del artículo", 32), txt("Por Lina Cuadrado · 00 mes 2027", 13), img("Foto", 300), bars([620, 600, 620, 580, 600, 400]), gap=18, style="max-width:720px"),
             f'<div class="box blk" style="width:380px;flex:none;display:flex;flex-direction:column;gap:12px">{lbl("Relacionado")}{img("Foto", 200)}{title("La espera · Maternidad", 18)}{btn("Descubrir la experiencia", True)}</div>', gap=64), "padding:80px"))
add("Newsletter", "Suscripción a las Cartas de la Casa.", ["Título", "Correo + botón"],
    mock(col(title("Recibe las Cartas de la Casa", 32), row(field("Correo electrónico", style="flex:1"), btn("Suscribirme", True), gap=0, style="width:560px"), gap=20, style="align-items:center"), "padding:80px;background:#ebebeb"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())

# ==========================================================================
# 12 MI UNIVERSO
# ==========================================================================
add = page("12", "mi-universo", "Mi universo — Área privada", "Una sola cuenta para las tres divisiones. Muestra solo lo que corresponde a las compras de cada cliente (una mamá no ve cursos para fotógrafos si no los ha comprado).", "Fase 3")
add("Menú", "Igual en todas las páginas, con la sesión iniciada.", NAV_NOTE, m_nav())
add("Bienvenida", "Saludo personal y acceso a lo más importante.", ["Bienvenida, [nombre].", "Frase: Un espacio para tus historias, tus experiencias y tus creaciones.", "Próxima experiencia (fecha, hora, preparación pendiente)"],
    mock(row(f1(lbl("Lina Cuadrado · Mi universo"), title("Bienvenida, María.", 48), txt("Un espacio para tus historias, tus experiencias y tus creaciones.", 16, 400, "#444"), gap=14, style="justify-content:center"),
             f'<div class="box blk" style="width:460px;flex:none;display:flex;flex-direction:column;gap:12px">{lbl("Tu próxima experiencia")}{title("La espera · Maternidad", 20)}{txt("Fecha · hora · modalidad Vínculo", 14)}{txt("Saldo pendiente: $ 385.000", 14, 500, "#000")}{row(btn("Ver preparación", True), btn("Pagar saldo"), gap=10)}</div>', gap=64), "padding:80px"))
tiles = [("Mis experiencias", "Reservas, horarios y preparación"), ("Mis historias", "Galerías privadas y fotografías"), ("Mis guías de preparación", "Vestuario y recomendaciones"), ("Mis pedidos", "Productos y seguimiento de envíos"), ("Mi Atelier", "Cursos, mentorías y formación"), ("Mis recursos digitales", "Guías y materiales adquiridos"), ("Mis pagos", "Anticipos, saldos y comprobantes"), ("Mis tarjetas regalo", "Códigos y saldos disponibles"), ("Mis favoritos", "Experiencias y productos guardados"), ("Mi Concierge", "Atención personalizada")]
add("Accesos del área privada", "Tarjetas con cada espacio del cliente. Solo aparecen las que aplican según lo que ha comprado.", [t for t, _ in tiles],
    mock(grid(5, *[f'<div class="box" style="display:flex;flex-direction:column;gap:10px;min-height:170px">{img("Ícono", 48, style="width:48px")}{title(t, 16)}{txt(d, 13)}</div>' for t, d in tiles], gap=16), "padding:80px"))
add("Mis historias (galería privada)", "Galería protegida (no pública ni en Google). El cliente selecciona las fotos incluidas en su modalidad y puede comprar adicionales o productos con ellas.", ["Fotos incluidas seleccionadas / disponibles", "Comprar fotografías adicionales o la galería completa", "Crear cuadro o book con estas fotos"],
    mock(col(row(title("Mis historias · Maternidad", 28), txt("Seleccionadas 12 de 20 incluidas", 14, 500, "#000"), style="justify-content:space-between;align-items:flex-end"),
             grid(6, *[f'<div style="position:relative">{img("Foto", 180)}<div style="position:absolute;top:8px;right:8px;width:18px;height:18px;border:1px solid #000;background:{"#000" if i % 3 == 0 else "#fff"}"></div></div>' for i in range(12)], gap=12),
             row(btn("Confirmar selección", True), btn("Comprar fotos adicionales"), btn("Crear un book con estas fotos"), gap=12), gap=24), "padding:80px"))
add("Mis pedidos", "Seguimiento del estado de cada pedido personalizado.", ["Pedido, producto, estado actual", "Línea de tiempo", "Aprobar diseño (cuando aplique)"],
    mock(col(title("Mis pedidos", 28), row(img("Foto", 100, style="width:100px;flex:none"), f1(title("The Heritage Book", 16), txt("Pedido #0000 · Estado: Aprobación del cliente", 13), row(*[f'<div class="bar" style="flex:1;height:4px;background:{"#000" if i < 4 else "#d9d9d9"}"></div>' for i in range(8)], gap=4), gap=10), btn("Aprobar diseño", True), gap=24, style="align-items:center;border:1px solid #ccc;padding:20px"), gap=24), "padding:80px"))
add("Footer", "Igual en todas las páginas.", FOOT_NOTE, m_foot())


# ==========================================================================
# PORTADA
# ==========================================================================
def build_index(files):
    rows = "".join(
        f'<tr><td style="padding:14px 16px;border-top:1px solid #ccc;font-weight:600">{p["code"]}</td>'
        f'<td style="padding:14px 16px;border-top:1px solid #ccc;font-weight:600;color:#000">{e(p["name"])}</td>'
        f'<td style="padding:14px 16px;border-top:1px solid #ccc;color:#555">{e(p["phase"])}</td>'
        f'<td style="padding:14px 16px;border-top:1px solid #ccc;color:#555">{len(p["secs"])} secciones</td>'
        f'<td style="padding:14px 16px;border-top:1px solid #ccc"><a href="anotado/{f}">Anotado</a> · <a href="completo/{f}">Vista completa</a></td></tr>'
        for p, f in zip(PAGES, files))
    arch = "".join(
        f'<div class="box blk f1" style="display:flex;flex-direction:column;gap:8px">{lbl(a)}{title(b, 36)}{txt(c, 15, 400, "#444")}</div>'
        for a, b, c in [("Experiences", "Vivir.", "Experiencias fotográficas: maternidad, newborn, primer año, seguimiento, infancia, familia y celebraciones."), ("Atelier", "Crear.", "Formación y dirección creativa: guías, mentorías, asesorías, cursos y workshops."), ("Maison", "Conservar.", "Boutique y estilo de vida: books, álbumes, cuadros, aromas, objetos y regalos.")])
    sitemap_nodes = "".join(f'<div class="box" style="padding:14px 16px;flex:1"><span class="lbl">{e(code)}</span>{title(n, 15, 600, "margin-top:4px")}</div>' for code, n in [("02", "La Casa"), ("03–05", "Experiences · reserva"), ("06–07", "Atelier"), ("08–09", "Maison"), ("10", "Concierge"), ("11", "Journal"), ("12", "Mi universo")])
    legend = "".join(row(f'<div style="width:120px;display:flex;justify-content:center">{a}</div>', txt(b, 15, 400, "#444"), gap=20, style="align-items:center") for a, b in [
        (img("Imagen", 56, style="width:110px"), "Bloque gris = foto o video real del estudio (nunca de banco ni IA)"),
        (bars([100, 80, 90], 6), "Barras grises = texto por escribir"),
        (btn("Botón"), "Botón o llamada a la acción"),
        ('<span class="badge" style="position:static">01</span>', "Número de sección (ver nota a la derecha en la versión anotada)")])
    body = f'''<div class="cover">
<div class="col" style="gap:16px">{lbl("Wireframes · Estructura del sitio web · V2 · según el brief")}
<div style="font-size:88px;font-weight:700;color:#000;line-height:1.05">Lina Cuadrado<br>Casa Creativa</div>
{txt("Propuesta de estructura para revisión con la clienta. Blanco y negro y sin diseño visual: el objetivo es aprobar qué páginas tendrá el sitio, qué secciones tiene cada página y qué información va en cada una. Una vez aprobada la estructura, pasamos a diseño.", 22, 400, "#404040", "max-width:1400px")}
{txt("Una casa. Diferentes maneras de crear, sentir y conservar.  ·  Sáchica · Boyacá · Colombia", 16, 500, "#000")}</div>
<div class="col" style="gap:20px">{lbl("Arquitectura de marca", "color:#000")}<div class="row" style="gap:24px">{arch}</div></div>
<div class="row" style="gap:48px;align-items:flex-start">
<div class="box blk f1" style="display:flex;flex-direction:column;gap:24px">{lbl("Mapa del sitio", "color:#000")}
<div class="row" style="justify-content:center"><div class="box" style="background:#000;color:#fff;padding:14px 24px"><span class="lbl" style="color:#aaa">01</span>{title("Home", 18, 600, "color:#fff;margin-top:4px")}</div></div>
<div class="row" style="gap:12px">{sitemap_nodes}</div>
{txt("Menú: Inicio · La Casa · Experiencias · Atelier · Maison · Journal · Concierge  +  botón “Reservar una experiencia”, carrito y Mi universo.", 14, 400, "#444")}
{txt("Carrito, checkout de Maison/Atelier, tarjetas regalo y panel administrativo usan las mismas piezas y se detallan en la siguiente versión.", 14, 400, "#444")}</div>
<div class="box blk" style="width:560px;flex:none;display:flex;flex-direction:column;gap:20px">{lbl("Cómo leer este wireframe", "color:#000")}{legend}</div></div>
<div class="col" style="gap:16px">{lbl("Páginas", "color:#000")}
<table style="border-collapse:collapse;font-size:15px;width:100%"><tr style="text-align:left;color:#737373;font-size:11px;letter-spacing:.12em;text-transform:uppercase"><th style="padding:8px 16px">#</th><th style="padding:8px 16px">Página</th><th style="padding:8px 16px">Fase</th><th style="padding:8px 16px">Tamaño</th><th style="padding:8px 16px">Abrir</th></tr>{rows}</table></div>
<div class="box f1" style="display:flex;flex-direction:column;gap:12px">{lbl("Pautas para la fase de diseño (no se aplican en este wireframe)", "color:#000")}
{txt("Paleta: Marfil #F5F2EA · Lino #D9CDBB · Piedra #A69A85 · Oliva #656B4F · Carbón #302E29", 15, 500, "#000")}
{txt("Tipografías de referencia: Cormorant Garamond, Bodoni Moda y Manrope (o equivalentes premium con licencia comercial).", 15, 400, "#444")}
{txt("Evitar: plantillas de fotografía convencionales, estética de Canva, colores estridentes, elementos gigantes, exceso de texto, mosaicos interminables, animaciones invasivas y fotos generadas con IA.", 15, 400, "#444")}
{txt("Referentes: Brunello Cucinelli y Loro Piana (lujo silencioso, composición editorial), Armatura (categorías, testimonios, blog) y Rise by Creatives (catálogo de formación).", 15, 400, "#444")}</div>
</div>'''
    (ROOT / "portada.html").write_text(doc("Lina Cuadrado · Portada de wireframes", body, 2048), encoding="utf-8")
    build_viewer(files)


VIEWER_CSS = """
:root{color-scheme:light}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:#f4f4f2;color:#111;font:16px/1.55 Inter,"Helvetica Neue",Arial,sans-serif;overflow-x:clip}
.wrap{max-width:1040px;margin:0 auto;padding:clamp(24px,5vw,64px) max(5vw,18px)}
.k{font-size:13px;color:#666;margin:0 0 10px}
h1{font-size:clamp(34px,7vw,52px);line-height:1.05;margin:0 0 16px;text-wrap:balance}
.lead{font-size:17px;color:#333;max-width:62ch;margin:0 0 28px}
.div{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0 0 36px}
.div div{background:#fff;border:1px solid #111;padding:14px}
.div b{display:block;font-size:20px}.div span{font-size:13px;color:#555}
h2{font-size:22px;margin:0 0 14px}
.list{display:grid;gap:10px;margin:0 0 36px;padding:0;list-style:none}
.list li{background:#fff;border:1px solid #d6d6d6;padding:16px;display:grid;grid-template-columns:44px minmax(0,1fr);gap:4px 12px;align-items:start}
.n{grid-row:span 3;background:#111;color:#fff;font-weight:700;font-size:14px;height:32px;display:flex;align-items:center;justify-content:center}
.t{font-weight:600;font-size:17px}.m{font-size:13px;color:#666}
.acts{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.acts a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:1px solid #111;color:#111;text-decoration:none;font-size:14px;font-weight:600}
.acts a.p{background:#111;color:#fff}
.acts a:focus-visible{outline:3px solid #111;outline-offset:2px}
.tip{font-size:14px;color:#444;background:#fff;border-left:3px solid #111;padding:12px 14px;margin:0 0 28px}
.foot{font-size:13px;color:#666}
.foot a{color:#111}
@media(max-width:600px){.div{grid-template-columns:minmax(0,1fr)}}
"""


def build_viewer(files):
    items = "".join(
        f'<li><span class="n">{p["code"]}</span><span class="t">{e(p["name"])}</span>'
        f'<span class="m">{e(p["phase"])} · {len(p["secs"])} secciones</span>'
        f'<span class="acts"><a class="p" href="completo/{f}">Ver página completa</a><a href="anotado/{f}">Ver con notas</a></span></li>'
        for p, f in zip(PAGES, files))
    body = f"""<div class="wrap">
<p class="k">Wireframes V2 · según el brief · blanco y negro</p>
<h1>Lina Cuadrado<br>Casa Creativa</h1>
<p class="lead">Estructura propuesta del sitio web para revisar con la clienta: qué páginas tiene, qué secciones lleva cada una y qué información va en cada sección. Sin diseño visual todavía.</p>
<div class="div"><div><b>Experiences</b><span>Vivir · experiencias fotográficas</span></div><div><b>Atelier</b><span>Crear · formación creativa</span></div><div><b>Maison</b><span>Conservar · boutique</span></div></div>
<p class="tip">En el celular cada página se ajusta al ancho de la pantalla; pellizca para ampliar. En “Ver con notas” la explicación de cada sección aparece debajo de ella.</p>
<h2>Páginas</h2>
<ul class="list">{items}</ul>
<p class="foot"><a href="portada.html">Ver la portada completa</a> (arquitectura de marca, mapa del sitio, leyenda y pautas de diseño).</p>
</div>"""
    html = ("<!DOCTYPE html>\n<html lang=\"es\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>Wireframes Lina Cuadrado</title>"
            f"<meta name=\"claude:search\" content=\"{SEARCH}\"><style>{VIEWER_CSS}</style></head><body>{body}</body></html>\n")
    (ROOT / "index.html").write_text(html, encoding="utf-8")


# --------------------------------------------------------------------------
# Versión limpia: frame de 1920 px, área segura centrada de 1140 px
# --------------------------------------------------------------------------
FRAME, SAFE = 1920, 1140
SIDE = (FRAME - SAFE) // 2  # 390
CLEAN_CSS = f"""
body{{background:#fff}}
.clean{{width:{FRAME}px;display:flex;flex-direction:column;background:#fff}}
.clean .mock{{width:{FRAME}px!important;padding-left:{SIDE}px!important;padding-right:{SIDE}px!important;border:none}}
.clean .mock[style$="flex-direction:row;"]{{padding-top:80px!important;padding-bottom:80px!important}}
.clean .mock:has(.hdr){{border-bottom:1px solid #ccc}}
.clean .hdr{{padding-left:0;padding-right:0;border-bottom:0}}
.clean .mock:has(.ftr){{background:#ebebeb}}
.clean .ftr{{padding-left:0;padding-right:0}}
.clean .bar{{max-width:100%}}
"""


def clean_header():
    nav = "".join(f"<span>{e(i)}</span>" for i in NAV_ITEMS)
    return (
        '<div class="hdr"><div class="top">'
        "<div><span>ES · COP</span><span>Buscar</span></div>"
        '<div class="logo"><b>LINA CUADRADO</b><span>CASA CREATIVA</span></div>'
        '<div style="justify-content:flex-end"><span>Mi universo</span><span>Carrito (0)</span></div>'
        f'</div><div class="nav" style="align-items:center;gap:36px">{nav}'
        f'{btn("Reservar una experiencia", True, "padding:10px 18px;letter-spacing:0;text-transform:none")}</div></div>'
    )


_SPLIT_TX = re.compile(r'<div class="col f1" style="gap:24px;justify-content:center;padding:(\d+)px">')


def to_clean(m):
    m = m.replace(header(), clean_header())
    m = m.replace('gap=14,\n', '')  # no-op guard
    m = m.replace('style="width:360px;flex:none"><h6 style="font-size:12px', 'style="width:280px;flex:none"><h6 style="font-size:12px')
    m = re.sub(r"width:(\d+)px;flex:none", lambda g: f"width:{round(int(g[1]) * .75) if int(g[1]) >= 480 else g[1]}px;flex:none", m)

    def tx(g):
        before = m[: g.start()]
        first = not before.rstrip().endswith("</div>")
        pad = "48px 64px 48px 0" if first else "48px 0 48px 64px"
        return f'<div class="col f1" style="gap:24px;justify-content:center;padding:{pad}">'

    return _SPLIT_TX.sub(tx, m)


def render_clean(p):
    fname = f"{p['code']}-{p['slug']}.html"
    stack = "".join(to_clean(m) for _, _, _, _, m in p["secs"])
    (ROOT / "limpio" / fname).write_text(
        doc(f"{p['code']} {p['name']} — 1920", f'<div class="clean">{stack}</div>', FRAME, FRAME, CLEAN_CSS),
        encoding="utf-8",
    )
    return fname


def main():
    (ROOT / "anotado").mkdir(parents=True, exist_ok=True)
    (ROOT / "completo").mkdir(parents=True, exist_ok=True)
    (ROOT / "limpio").mkdir(parents=True, exist_ok=True)
    files = [render(p) for p in PAGES]
    for p in PAGES:
        render_clean(p)
    build_index(files)
    for p, f in zip(PAGES, files):
        print(f"{p['code']} {p['name']}: {len(p['secs'])} secciones -> {f}")


if __name__ == "__main__":
    main()
