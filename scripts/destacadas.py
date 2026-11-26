"""Portadas para las historias destacadas de Instagram (1080x1920; Instagram recorta un círculo central)."""
import math

from PIL import ImageDraw

import estilo
from estilo import DORADO, DORADO_CLARO, RAIZ, fuente, texto_dorado, arco_gotico, rombo

VW, VH = 1080, 1920
SALIDA = RAIZ / "perfil" / "destacadas"
CX, CY = VW / 2, VH / 2


def base(semilla):
    w0, h0 = estilo.W, estilo.H
    estilo.W, estilo.H = VW, VH
    try:
        img = estilo.lienzo(brillo_verde=(0.5, 0.5), intensidad=0.7, semilla=semilla)
    finally:
        estilo.W, estilo.H = w0, h0
    d = ImageDraw.Draw(img)
    for r, a, g in [(430, 230, 4), (405, 120, 2)]:
        d.ellipse([CX - r, CY - r, CX + r, CY + r], outline=DORADO + (a,), width=g)
    for ang in (0, 90, 180, 270):
        x = CX + 430 * math.cos(math.radians(ang))
        y = CY + 430 * math.sin(math.radians(ang))
        rombo(d, x, y, 14)
    return img


def colecciones():
    img = base(91)
    d = ImageDraw.Draw(img)
    for i, x in enumerate([CX - 230, CX - 105, CX + 20, CX + 145]):
        arco_gotico(d, x + 0, CY + 190, 85, 360, DORADO_CLARO + (255,), grosor=5)
    return img


def texto(simbolo, tam, semilla, dy=0):
    img = base(semilla)
    texto_dorado(img, (CX, CY + dy), simbolo, fuente("titulo", tam))
    return img


PORTADAS = {
    "colecciones": colecciones,
    "novedades": lambda: texto("Nº", 330, 92, dy=-10),
    "podcast": lambda: texto("AP", 330, 93, dy=-10),
    "lupin": lambda: texto("813", 300, 94, dy=-10),
    "resenas": lambda: texto("«»", 380, 95, dy=-40),
    "regalos": lambda: texto("✦", 1, 96),  # sustituido abajo
}


def regalos():
    img = base(96)
    d = ImageDraw.Draw(img)
    # lazo sencillo: dos rombos y un nudo
    for s in (-1, 1):
        d.polygon([(CX, CY), (CX + s * 210, CY - 140), (CX + s * 210, CY + 140)], outline=DORADO_CLARO + (255,), width=6)
    d.ellipse([CX - 36, CY - 36, CX + 36, CY + 36], fill=DORADO + (255,))
    d.line([(CX - 20, CY + 30), (CX - 120, CY + 260)], fill=DORADO_CLARO + (255,), width=6)
    d.line([(CX + 20, CY + 30), (CX + 120, CY + 260)], fill=DORADO_CLARO + (255,), width=6)
    return img


PORTADAS["regalos"] = regalos

if __name__ == "__main__":
    for nombre, f in PORTADAS.items():
        estilo.guardar(f(), SALIDA / f"destacada_{nombre}.jpg")
