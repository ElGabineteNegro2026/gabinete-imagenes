"""Promoción en Instagram del episodio VI de Archivos Prohibidos (Hombres lobo: los procesos reales).

Publicado en iVoox el 1-12-2026. Genera la imagen del feed (1080x1350) y la historia con enlace (1080x1920).
La historia deja libre la franja y=1380-1600 para la pegatina de enlace de Buffer.
"""
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))

from PIL import ImageDraw  # noqa: E402

import estilo  # noqa: E402
from estilo import *  # noqa: F401,F403,E402
from reels import VW, VH, fondo_vertical, logo_v, marco_v, pegar_centrado, portada_img  # noqa: E402

N = RECURSOS / "novedades"
PORTADA = N / "el-libro-de-los-licantropos_portada.jpg"
LAMINA = N / "el-libro-de-los-licantropos_lamina_cranach.jpg"
SALIDA = RAIZ / "publicaciones" / "2026-12-07_semana"


def fondo_grabado(img, tam, alfa=30):
    f = sepia_grabado(LAMINA, (0, 0, 1920, 2350), tam, oscuro=(0, 0, 0), claro=(150, 120, 80))
    f.putalpha(alfa)
    img.alpha_composite(f)


def post():
    img = lienzo(brillo_verde=(0.5, 0.5), intensidad=0.5, semilla=96)
    fondo_grabado(img, (W, H))
    marco(img)
    rotulo(img, (W / 2, 120), "Archivos Prohibidos  ·  Episodio VI", 24)
    texto_dorado(img, (W / 2, 205), "El muchacho que", fuente("titulo", 80))
    texto_dorado(img, (W / 2, 295), "decía ser lobo", fuente("titulo", 80))
    rotulo(img, (W / 2, 366), "Burdeos  ·  1603", 24, color=CREMA, espaciado=8)
    separador(img, W / 2, 404)
    portada(img, PORTADA, (W / 2 - 60, 760), 600)
    m = monograma(190)
    img.alpha_composite(m, (W // 2 + 150, 930))
    parrafo(img, W / 2, 1090, "Los procesos reales de licantropía, de las Landas a Allariz.",
            fuente("texto_bold", 34), ancho_max=900)
    parrafo(img, W / 2, 1150, "Episodio ya disponible. Enlace en la bio.", fuente("cursiva", 34), color=DORADO_CLARO)
    logo_pie(img, y=1266, ancho=200)
    return img


def historia():
    img = fondo_vertical(97, intensidad=0.65)
    fondo_grabado(img, (VW, VH), alfa=26)
    marco_v(img)
    rotulo(img, (VW / 2, 250), "Archivos Prohibidos  ·  Episodio VI", 30)
    texto_dorado(img, (VW / 2, 350), "Hombres lobo", fuente("titulo", 110))
    parrafo(img, VW / 2, 420, "Los procesos reales", fuente("cursiva", 56), color=DORADO_CLARO, ancho_max=900)
    pegar_centrado(img, portada_img(PORTADA, 700), VW / 2, 900)
    parrafo(img, VW / 2, 1290, "¿Monstruo, loco o niño abandonado?", fuente("texto_bold", 46), ancho_max=900)
    logo_v(img, y=1700, ancho=320)
    return img


if __name__ == "__main__":
    guardar(post(), SALIDA / "2026-12-10_podcast_ep06.jpg")
    guardar(historia(), SALIDA / "2026-12-10_historia_podcast_ep06.jpg")
