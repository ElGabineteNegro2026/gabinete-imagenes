"""Estilo visual de El Gabinete Negro para Instagram (1080x1350, 4:5).

Paleta: negro #0B0B0B, dorado #C9A24B, verde botella #0F3D2E, crema #EFE6D2.
Tipografías (libres, OFL): Playfair Display (títulos),
Cinzel (rótulos en versalitas) y Cormorant Garamond (texto).
"""
from pathlib import Path
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "fuentes"
MARCA = RAIZ / "marca"
RECURSOS = RAIZ / "recursos"

W, H = 1080, 1350
NEGRO = (11, 11, 11)
DORADO = (201, 162, 75)
DORADO_OSC = (140, 108, 48)
DORADO_CLARO = (232, 207, 140)
VERDE = (15, 61, 46)
CREMA = (239, 230, 210)
SEPIA = (112, 84, 52)


def fuente(nombre, tam):
    archivos = {
        "titulo": "playfair-display-latin-600-normal.ttf",
        "rotulo": "cinzel-latin-500-normal.ttf",
        "rotulo_bold": "cinzel-latin-700-normal.ttf",
        "texto": "cormorant-garamond-latin-500-normal.ttf",
        "texto_bold": "cormorant-garamond-latin-700-normal.ttf",
        "cursiva": "cormorant-garamond-latin-500-italic.ttf",
    }
    if nombre == "titulo":
        tam = int(tam * 0.86)  # Playfair es más ancha que la gótica original
    return ImageFont.truetype(str(FUENTES / archivos[nombre]), tam)


# ---------------------------------------------------------------- fondo
def lienzo(brillo_verde=(0.5, 0.42), intensidad=0.55, base=NEGRO, semilla=7):
    """Fondo negro con resplandor verde botella, viñeta y grano de papel."""
    rng = np.random.default_rng(semilla)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = brillo_verde[0] * W, brillo_verde[1] * H
    d = np.sqrt(((xx - cx) / W) ** 2 + ((yy - cy) / H) ** 2)
    glow = np.clip(1 - d / 0.62, 0, 1) ** 1.8 * intensidad
    img = np.zeros((H, W, 3), np.float32)
    for i in range(3):
        img[..., i] = base[i] + (VERDE[i] - base[i]) * glow
    # viñeta
    dv = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
    img *= (1 - np.clip(dv - 0.32, 0, 1) * 1.1)[..., None]
    # grano y fibras de papel viejo
    img += rng.normal(0, 4.0, (H, W, 1))
    fibras = rng.normal(0, 1, (H // 6, W // 2)).astype(np.float32)
    fibras = np.array(Image.fromarray(fibras).resize((W, H), Image.BILINEAR))
    img += fibras[..., None] * 2.2
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def degradado_dorado(ancho, alto):
    """Textura dorada metálica (vertical) para rellenar texto y adornos."""
    y = np.linspace(0, 1, alto)[:, None]
    stops = [(0, DORADO_OSC), (0.35, DORADO_CLARO), (0.55, DORADO), (1, DORADO_OSC)]
    out = np.zeros((alto, 1, 3))
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        m = (y >= p0) & (y <= p1)
        t = (y - p0) / (p1 - p0)
        for i in range(3):
            out[..., i] = np.where(m, c0[i] + (c1[i] - c0[i]) * t, out[..., i])
    out = np.repeat(out, ancho, axis=1)
    return Image.fromarray(out.astype(np.uint8)).convert("RGBA")


# ---------------------------------------------------------------- texto
def medir(texto, f):
    l, t, r, b = f.getbbox(texto)
    return r - l, b - t


def texto_dorado(img, xy, texto, f, anchor="mm", sombra=True, espaciado=0):
    """Texto con relleno dorado metálico y sombra suave."""
    mascara = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(mascara)
    if espaciado:
        _texto_espaciado(d, xy, texto, f, 255, anchor, espaciado)
    else:
        d.text(xy, texto, font=f, fill=255, anchor=anchor)
    if sombra:
        s = mascara.filter(ImageFilter.GaussianBlur(6))
        capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
        capa.putalpha(s.point(lambda v: int(v * 0.8)))
        img.alpha_composite(capa, (0, 3))
    bbox = mascara.getbbox()
    if not bbox:
        return
    oro = Image.new("RGBA", img.size, (0, 0, 0, 0))
    g = degradado_dorado(bbox[2] - bbox[0], bbox[3] - bbox[1])
    oro.paste(g, bbox[:2])
    oro.putalpha(mascara)
    img.alpha_composite(oro)


def _texto_espaciado(d, xy, texto, f, fill, anchor, esp):
    total = sum(f.getlength(c) for c in texto) + esp * (len(texto) - 1)
    x, y = xy
    if anchor[0] == "m":
        x -= total / 2
    elif anchor[0] == "r":
        x -= total
    for c in texto:
        d.text((x, y), c, font=f, fill=fill, anchor="l" + anchor[1])
        x += f.getlength(c) + esp


def rotulo(img, xy, texto, tam=26, color=DORADO, anchor="mm", espaciado=6, f=None):
    d = ImageDraw.Draw(img)
    _texto_espaciado(d, xy, texto.upper(), f or fuente("rotulo", tam), color, anchor, espaciado)


def parrafo(img, centro_x, y, texto, f, color=CREMA, ancho_max=820, interlinea=1.32, anchor="ma"):
    """Párrafo centrado con ajuste de línea. Devuelve la y final."""
    d = ImageDraw.Draw(img)
    lineas = []
    for bloque in texto.split("\n"):
        palabras, actual = bloque.split(), ""
        for p in palabras:
            prueba = (actual + " " + p).strip()
            if f.getlength(prueba) <= ancho_max:
                actual = prueba
            else:
                lineas.append(actual)
                actual = p
        lineas.append(actual)
    alto = f.size * interlinea
    for i, l in enumerate(lineas):
        d.text((centro_x, y + i * alto), l, font=f, fill=color, anchor=anchor)
    return y + len(lineas) * alto


# ---------------------------------------------------------------- adornos
def marco(img, margen=38):
    """Doble filete dorado con rombos en las esquinas."""
    d = ImageDraw.Draw(img)
    m1, m2 = margen, margen + 11
    d.rectangle([m1, m1, W - m1, H - m1], outline=DORADO + (230,), width=2)
    d.rectangle([m2, m2, W - m2, H - m2], outline=DORADO + (120,), width=1)
    for (x, y) in [(m1, m1), (W - m1, m1), (m1, H - m1), (W - m1, H - m1)]:
        rombo(d, x, y, 11)


def rombo(d, x, y, r, relleno=DORADO):
    d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=relleno + (255,))
    d.polygon([(x, y - r + 4), (x + r - 4, y), (x, y + r - 4), (x - r + 4, y)], fill=NEGRO + (255,))
    d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=relleno + (255,))


def separador(img, cx, y, ancho=320):
    d = ImageDraw.Draw(img)
    d.line([(cx - ancho / 2, y), (cx - 18, y)], fill=DORADO + (200,), width=1)
    d.line([(cx + 18, y), (cx + ancho / 2, y)], fill=DORADO + (200,), width=1)
    rombo(d, cx, y, 9)
    for s in (-1, 1):
        d.ellipse([cx + s * ancho / 2 - 3, y - 3, cx + s * ancho / 2 + 3, y + 3], fill=DORADO + (220,))


def logo_pie(img, y=1262, ancho=300):
    logo = Image.open(MARCA / "logo.png").convert("RGBA")
    logo = logo.resize((ancho, int(logo.height * ancho / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, ((W - ancho) // 2, y - logo.height // 2))


def monograma(tam):
    m = Image.open(MARCA / "monograma.png").convert("RGBA")
    return m.resize((tam, tam), Image.LANCZOS)


def portada(img, ruta, centro, alto, angulo=0, borde=True):
    """Coloca una portada 2:3 con sombra y filete dorado fino."""
    p = Image.open(ruta).convert("RGBA")
    ancho = int(p.width * alto / p.height)
    p = p.resize((ancho, alto), Image.LANCZOS)
    if borde:
        d = ImageDraw.Draw(p)
        d.rectangle([0, 0, ancho - 1, alto - 1], outline=DORADO + (200,), width=2)
    pad = 60
    cap = Image.new("RGBA", (ancho + 2 * pad, alto + 2 * pad), (0, 0, 0, 0))
    sombra = Image.new("RGBA", (ancho, alto), (0, 0, 0, 210))
    cap.alpha_composite(sombra, (pad + 8, pad + 16))
    cap = cap.filter(ImageFilter.GaussianBlur(18))
    cap.alpha_composite(p, (pad, pad))
    if angulo:
        cap = cap.rotate(angulo, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(cap, (int(centro[0] - cap.width / 2), int(centro[1] - cap.height / 2)))
    return ancho, alto


def sepia_grabado(ruta, caja, tam, oscuro=(28, 20, 12), claro=(233, 220, 190)):
    """Convierte una imagen en un duotono sepia con trama de grabado."""
    im = Image.open(ruta).convert("L").crop(caja)
    im = ImageOps.fit(im, tam, Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=1)
    a = (np.asarray(im).astype(np.float32) / 255) ** 0.8
    # trama de líneas horizontales finas, más marcadas en las sombras
    lineas = (np.sin(np.arange(tam[1]) * np.pi / 2.2)[:, None] * 0.5 + 0.5)
    a = np.clip(a - (1 - a) * lineas * 0.22, 0, 1)
    out = np.zeros((tam[1], tam[0], 3), np.float32)
    for i in range(3):
        out[..., i] = oscuro[i] + (claro[i] - oscuro[i]) * a
    return Image.fromarray(out.astype(np.uint8)).convert("RGBA")


def arco_gotico(d, x, y, ancho, alto, color, grosor=3):
    """Puerta de arco apuntado: x,y = esquina inferior izquierda."""
    r = ancho
    recto = alto - ancho * 0.87
    pts_izq, pts_der = [], []
    import math
    for i in range(41):
        t = math.radians(60 * i / 40)
        # arco izquierdo: centro en el lado derecho
        pts_izq.append((x + ancho - r * math.cos(t), y - recto - r * math.sin(t)))
        pts_der.append((x + r * math.cos(t), y - recto - r * math.sin(t)))
    contorno = [(x, y), (x, y - recto)] + pts_izq[1:] + list(reversed(pts_der))[:-1] + [(x + ancho, y - recto), (x + ancho, y)]
    d.line(contorno, fill=color, width=grosor, joint="curve")
    return contorno


def guardar(img, ruta):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(ruta, "JPEG", quality=93, optimize=True, progressive=True)
    print("guardado", ruta.relative_to(RAIZ))


# ================================================================ v2 (8-12-2026): más calidad
# Fondos ilustrados a sangre, portadas con volumen, grano unificado y JPG sin submuestreo de color.

def duotono(im_l, sombras=(8, 12, 10), medios=(74, 56, 34), luces=(226, 210, 176), gamma=1.0):
    """Luminancia (L) -> tres tonos: negro verdoso, sepia y crema de grabado."""
    a = (np.asarray(im_l).astype(np.float32) / 255) ** gamma
    s, m, l = (np.array(c, np.float32) for c in (sombras, medios, luces))
    t1 = np.clip(a * 2, 0, 1)[..., None]
    t2 = np.clip(a * 2 - 1, 0, 1)[..., None]
    out = np.where(a[..., None] < 0.5, s + (m - s) * t1, m + (l - m) * t2)
    return Image.fromarray(out.astype(np.uint8)).convert("RGBA")


def fondo_ilustrado(ruta, tam=None, caja=None, foco=(0.5, 0.5), oscuridad=0.62, desenfoque=0,
                    color=False, zoom=1.0, arriba=0.55, abajo=0.65):
    """Ilustración a sangre como fondo: recorte al formato, duotono (o color apagado), oscurecida,
    con degradados arriba y abajo para que el texto se lea y viñeta. tam=(ancho, alto)."""
    tw, th = tam or (W, H)
    im = Image.open(ruta)
    if caja:
        im = im.crop(caja)
    im = ImageOps.fit(im.convert("RGB"), (int(tw * zoom), int(th * zoom)), Image.LANCZOS, centering=foco)
    if zoom != 1.0:
        x = int((im.width - tw) * foco[0]); y = int((im.height - th) * foco[1])
        im = im.crop((x, y, x + tw, y + th))
    if desenfoque:
        im = im.filter(ImageFilter.GaussianBlur(desenfoque))
    if color:
        base = ImageOps.autocontrast(im, cutoff=1)
        a = np.asarray(base).astype(np.float32)
        gris = a.mean(axis=2, keepdims=True)
        a = gris + (a - gris) * 0.55          # color apagado
        a = a * np.array([1.0, 0.95, 0.86])   # calidez de sepia
        capa = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    else:
        capa = duotono(ImageOps.autocontrast(im.convert("L"), cutoff=1))
    a = np.asarray(capa).astype(np.float32)[..., :3]
    yy, xx = np.mgrid[0:th, 0:tw].astype(np.float32)
    v = 1 - oscuridad
    # degradados verticales: arriba y abajo casi negros para los textos
    g = np.ones((th, tw), np.float32) * v
    g *= 1 - np.clip(1 - yy / (th * 0.38), 0, 1) ** 1.6 * arriba
    g *= 1 - np.clip((yy - th * 0.58) / (th * 0.42), 0, 1) ** 1.4 * abajo
    dv = np.sqrt(((xx - tw / 2) / tw) ** 2 + ((yy - th / 2) / th) ** 2)
    g *= 1 - np.clip(dv - 0.28, 0, 1) * 1.3
    a = a * g[..., None] + np.array(NEGRO, np.float32) * (1 - g[..., None]) * 0.0
    # toque de verde botella en las sombras
    a += np.array(VERDE, np.float32) * (1 - np.clip(a.mean(axis=2, keepdims=True) / 60, 0, 1)) * 0.35
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def portada_volumen(img, ruta, centro, alto, angulo=0, brillo=True):
    """Portada como objeto: lomo con relieve, cantos de página, sombra de contacto y sombra larga.
    Mucho más cercana a una foto de producto que la portada plana."""
    p = Image.open(ruta).convert("RGBA")
    ancho = int(p.width * alto / p.height)
    p = p.resize((ancho, alto), Image.LANCZOS)
    a = np.asarray(p).astype(np.float32)
    x = np.arange(ancho, dtype=np.float32)[None, :, None]
    # lomo: banda oscura + línea de luz (la bisagra de la tapa dura)
    lomo = np.clip(1 - x / (ancho * 0.045), 0, 1)
    a[..., :3] *= 1 - lomo * 0.45
    bisagra = np.exp(-((x - ancho * 0.052) / (ancho * 0.006)) ** 2)
    a[..., :3] += bisagra * 38
    if brillo:  # reflejo diagonal muy suave
        yy = np.arange(alto, dtype=np.float32)[:, None, None]
        diag = (x / ancho + yy / alto * 0.6)
        a[..., :3] += np.exp(-((diag - 0.55) / 0.22) ** 2) * 14
    p = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    # cantos de página (derecha y abajo), color crema con rayado
    canto = 9
    lib = Image.new("RGBA", (ancho + canto, alto + canto), (0, 0, 0, 0))
    d = ImageDraw.Draw(lib)
    d.polygon([(ancho, 3), (ancho + canto, canto), (ancho + canto, alto + canto - 2), (ancho, alto - 1)],
              fill=(206, 194, 166, 255))
    d.polygon([(3, alto), (ancho, alto), (ancho + canto, alto + canto), (canto, alto + canto)],
              fill=(186, 174, 146, 255))
    for k in range(2, canto, 2):
        d.line([(ancho + k, k + 2), (ancho + k, alto + k - 3)], fill=(160, 148, 122, 255), width=1)
    lib.alpha_composite(p, (0, 0))
    # sombras: contacto (corta, densa) + ambiente (larga, difusa)
    pad = 120
    cap = Image.new("RGBA", (lib.width + 2 * pad, lib.height + 2 * pad), (0, 0, 0, 0))
    amb = Image.new("RGBA", cap.size, (0, 0, 0, 0))
    ImageDraw.Draw(amb).rectangle([pad + 20, pad + 40, pad + lib.width + 24, pad + lib.height + 46], fill=(0, 0, 0, 200))
    amb = amb.filter(ImageFilter.GaussianBlur(42))
    con = Image.new("RGBA", cap.size, (0, 0, 0, 0))
    ImageDraw.Draw(con).rectangle([pad + 4, pad + 8, pad + lib.width + 4, pad + lib.height + 8], fill=(0, 0, 0, 235))
    con = con.filter(ImageFilter.GaussianBlur(8))
    cap.alpha_composite(amb)
    cap.alpha_composite(con)
    cap.alpha_composite(lib, (pad, pad))
    if angulo:
        cap = cap.rotate(angulo, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(cap, (int(centro[0] - cap.width / 2), int(centro[1] - cap.height / 2)))
    return ancho, alto


def halo(img, centro, radio, color=DORADO, fuerza=0.22):
    """Luz cálida detrás de un objeto (como una vela fuera de cuadro)."""
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt((xx - centro[0]) ** 2 + (yy - centro[1]) ** 2) / radio
    g = np.clip(1 - d, 0, 1) ** 2.2 * fuerza
    capa = np.zeros((h, w, 4), np.uint8)
    capa[..., :3] = color
    capa[..., 3] = (g * 255).astype(np.uint8)
    img.alpha_composite(Image.fromarray(capa, "RGBA"))


def titulo_legible(img, xy, texto, f, anchor="mm"):
    """Título dorado con un velo oscuro difuso detrás: se lee sobre cualquier ilustración."""
    velo = Image.new("L", img.size, 0)
    ImageDraw.Draw(velo).text(xy, texto, font=f, fill=255, anchor=anchor)
    velo = velo.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(22))
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
    capa.putalpha(velo.point(lambda v: int(v * 0.75)))
    img.alpha_composite(capa)
    texto_dorado(img, xy, texto, f, anchor=anchor)


def acabado(img, grano=4.5, semilla=3, motas=10):
    """Pasada final común: grano de película sobre todo (une fondo, portada y texto) y motas de polvo."""
    rng = np.random.default_rng(semilla)
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    h, w = a.shape[:2]
    a += rng.normal(0, grano, (h, w, 1))
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(out)
    for _ in range(motas):
        x, y, r = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(0.5, 1.2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=CREMA + (int(rng.uniform(15, 40)),))
    return out


def guardar_hq(img, ruta):
    """JPG a máxima calidad útil: 4:4:4 (sin submuestreo de color: el dorado fino no se emborrona)."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(ruta, "JPEG", quality=95, subsampling=0, optimize=True, progressive=True)
    print("guardado", ruta.relative_to(RAIZ))


# ================================================================ v3 (8-12-2026): el libro en 3D, también en las imágenes fijas
import math  # noqa: E402

# ------------------------------------------------------------ libro en 3D (firma del Gabinete)
def _coef_perspectiva(dst, src):
    """Coeficientes de Image.PERSPECTIVE que llevan el cuadrilátero dst (salida) al src (entrada)."""
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    return np.linalg.solve(np.array(A, float), np.array(b, float))


def _cara(textura, quad, tam, luz):
    w, h = textura.size
    c = _coef_perspectiva(quad, [(0, 0), (w, 0), (w, h), (0, h)])
    im = textura.transform(tam, Image.PERSPECTIVE, tuple(c), Image.BICUBIC)
    m = Image.new("L", tam, 0)
    ImageDraw.Draw(m).polygon(quad, fill=255)
    if luz != 1:
        im = Image.eval(im.convert("RGB"), lambda v: int(min(255, v * luz))).convert("RGBA")
    im.putalpha(m)
    return im


_TEX = {}


def libro_3d(frente, lomo, angulo, alto=1100, grosor=None, ss=1.5, grosor_rel=None):
    """Tapa dura en 3D girando sobre su eje vertical. angulo < 0 enseña el lomo; > 0, el canto de las páginas.
    frente y lomo: rutas a las caras (la del lomo sale de la cubierta completa de KDP). Devuelve RGBA recortada."""
    clave = (str(frente), str(lomo), alto, grosor_rel)
    if clave not in _TEX:
        F = Image.open(frente).convert("RGBA")
        H = int(alto * ss); Wf = int(F.width * H / F.height)
        F = F.resize((Wf, H), Image.LANCZOS)
        L = Image.open(lomo).convert("RGBA") if lomo else lomo_liso(F, int(Wf * (grosor_rel or 0.075)))
        D = grosor or int(L.width * H / L.height)
        L = L.resize((D, H), Image.LANCZOS)
        P = Image.new("RGBA", (D, H), (214, 202, 172, 255))  # canto de las páginas, con rayado
        dp = ImageDraw.Draw(P)
        for x in range(0, D, 3):
            dp.line([(x, 0), (x, H)], fill=(178, 166, 138, 255))
        _TEX[clave] = (F, L, P, Wf, H, D)
    F, L, P, w, h, d = _TEX[clave]
    th = math.radians(angulo)
    foco = h * 3.2
    lado = int(max(w, d) * 1.6 + h * 0.2)
    tam = (lado, int(h * 1.25))
    cx, cy = tam[0] / 2, tam[1] / 2

    def proy(x, y, z):
        xr = x * math.cos(th) + z * math.sin(th)
        zr = -x * math.sin(th) + z * math.cos(th)
        s = foco / (foco + zr)
        return (cx + xr * s, cy + y * s), zr

    def esquinas(pts):
        return [proy(*p)[0] for p in pts]

    hy = h / 2
    caras = []
    # frente (z = -d/2), normal (0,0,-1)
    caras.append((F, esquinas([(-w / 2, -hy, -d / 2), (w / 2, -hy, -d / 2), (w / 2, hy, -d / 2), (-w / 2, hy, -d / 2)]),
                  -math.cos(th), 1.0))
    # lomo (x = -w/2), normal (-1,0,0) -> z' = sin(th)
    caras.append((L, esquinas([(-w / 2, -hy, d / 2), (-w / 2, -hy, -d / 2), (-w / 2, hy, -d / 2), (-w / 2, hy, d / 2)]),
                  math.sin(th), 0.78))
    # canto de páginas (x = +w/2), normal (1,0,0) -> z' = -sin(th)
    caras.append((P, esquinas([(w / 2, -hy, -d / 2), (w / 2, -hy, d / 2), (w / 2, hy, d / 2), (w / 2, hy, -d / 2)]),
                  -math.sin(th), 0.9))
    out = Image.new("RGBA", tam, (0, 0, 0, 0))
    # sombra en el suelo
    sombra = Image.new("L", tam, 0)
    ImageDraw.Draw(sombra).ellipse([cx - w * 0.55, cy + hy * 0.93, cx + w * 0.55, cy + hy * 1.07], fill=190)
    sombra = sombra.filter(ImageFilter.GaussianBlur(h * 0.03))
    capa = Image.new("RGBA", tam, (0, 0, 0, 255)); capa.putalpha(sombra)
    out.alpha_composite(capa)
    for tex, quad, nz, base in sorted(caras, key=lambda c: c[2], reverse=True):
        if nz >= -0.02:   # de espaldas a la cámara
            continue
        luz = base * (0.82 + 0.18 * min(1, -nz))
        out.alpha_composite(_cara(tex, [(x, y) for x, y in quad], tam, luz))
    # brillo que barre la tapa según el giro
    fq = caras[0][1]
    if caras[0][2] < 0:
        m = Image.new("L", tam, 0)
        ImageDraw.Draw(m).polygon(fq, fill=255)
        xs = np.arange(tam[0], dtype=np.float32)[None, :]
        centro = cx + (angulo / 40) * w * 0.9
        banda = np.exp(-((xs - centro) / (w * 0.22)) ** 2) * 34
        brillo = Image.fromarray(np.repeat(banda, tam[1], 0).astype(np.uint8), "L")
        brillo = Image.fromarray(np.minimum(np.asarray(brillo), np.asarray(m)).astype(np.uint8))
        luzc = Image.new("RGBA", tam, (255, 240, 210, 0)); luzc.putalpha(brillo)
        out.alpha_composite(luzc)
    out = out.crop(out.getbbox())
    return out.resize((int(out.width / ss), int(out.height / ss)), Image.LANCZOS)


def sello_lacre(diam=200):
    """Sello de lacre con el monograma: la firma de cierre de cada reel («Rescatamos piezas»)."""
    s = diam * 2
    r = np.random.default_rng(4)
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    ang = np.arctan2(yy - s / 2, xx - s / 2)
    rad = np.hypot(xx - s / 2, yy - s / 2)
    borde = s * 0.45 + s * 0.018 * np.sin(ang * 7 + 1) + s * 0.01 * np.sin(ang * 13)
    a = np.clip((borde - rad) / 3, 0, 1)
    rel = np.clip(1 - rad / borde, 0, 1)
    base = np.stack([96 + 70 * rel, 14 + 16 * rel, 16 + 14 * rel], -1)
    anillo = np.exp(-((rad - s * 0.33) / (s * 0.012)) ** 2)[..., None] * 40
    base = base - anillo + r.normal(0, 3, (s, s, 1))
    img = Image.fromarray(np.clip(np.concatenate([base, a[..., None] * 255], -1), 0, 255).astype(np.uint8), "RGBA")
    mono = Image.open(MARCA / "monograma.png").convert("RGBA").resize((int(s * 0.46),) * 2, Image.LANCZOS)
    alfa = mono.getchannel("A")
    oro = Image.new("RGBA", mono.size, DORADO_CLARO + (255,)); oro.putalpha(alfa.point(lambda v: int(v * 0.85)))
    sombra = Image.new("RGBA", mono.size, (40, 0, 0, 255)); sombra.putalpha(alfa.point(lambda v: int(v * 0.7)))
    o = (s - mono.width) // 2
    img.alpha_composite(sombra, (o + 3, o + 4)); img.alpha_composite(oro, (o, o))
    sh = Image.new("RGBA", (s + 40, s + 40), (0, 0, 0, 0))
    sm = Image.new("L", sh.size, 0); sm.paste(img.getchannel("A"), (26, 30))
    sh.putalpha(sm.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.7)))
    sh.alpha_composite(img, (20, 20))
    return sh.resize((diam + 20, diam + 20), Image.LANCZOS)




def libro_3d_en(img, frente, lomo, centro, alto, angulo=-24, grosor_rel=None):
    """Coloca el libro en 3D (con su sombra en el suelo) centrado en `centro`. angulo -20/-28: se ve el lomo.
    lomo=None: lomo liso del color de la tapa (para libros sin cubierta completa)."""
    lib = libro_3d(frente, lomo, angulo, alto=alto, grosor_rel=grosor_rel)
    img.alpha_composite(lib, (int(centro[0] - lib.width / 2), int(centro[1] - lib.height / 2)))
    return lib.size


def sello_en(img, centro, diam=150):
    """El sello de lacre del Gabinete, fijo (para la esquina del libro)."""
    s = sello_lacre(diam)
    img.alpha_composite(s, (int(centro[0] - s.width / 2), int(centro[1] - s.height / 2)))


def lomo_liso(frente_rgba, ancho):
    """Lomo sin texto, del color del borde izquierdo de la portada y con dos filetes dorados.
    Para libros cuya cubierta completa no tenemos: no inventa un diseño de lomo que no existe."""
    a = np.asarray(frente_rgba.convert("RGB")).astype(np.float32)
    col = np.median(a[:, : max(4, a.shape[1] // 40)].reshape(-1, 3), axis=0) * 0.85
    h = frente_rgba.height
    L = Image.new("RGBA", (ancho, h), tuple(int(c) for c in col) + (255,))
    d = ImageDraw.Draw(L)
    for y in (int(h * 0.06), int(h * 0.94)):
        d.line([(0, y), (ancho, y)], fill=DORADO + (200,), width=2)
        d.line([(0, y + 6), (ancho, y + 6)], fill=DORADO + (120,), width=1)
    return L
