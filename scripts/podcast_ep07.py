"""Promoción en Instagram del episodio VII de Archivos Prohibidos (La guerra de los mundos).

Publicado en iVoox el 27-12-2026. Imagen del feed (1080x1350) e historia con enlace (1080x1920).
La historia deja libre la franja y=1380-1600 para la pegatina de enlace de Buffer.
La protagonista es la lámina de Warwick Goble (dominio público), no el libro: su anuncio sale el 1-1-2027.
"""
from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-12-28_semana"
LAMINA = RECURSOS / "novedades" / "la-guerra-de-los-mundos_lamina_uno_a_uno.jpg"
CAJA = (152, 34, 1318, 1640)  # el trípode, sin el margen blanco del papel


def lamina(img, centro, alto):
    """La lámina en sepia, como una estampa: sombra, borde de papel y filete dorado."""
    im = Image.open(LAMINA).convert("L").crop(CAJA)
    im = im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)
    im = duotono(ImageOps.autocontrast(im, cutoff=1), sombras=(18, 14, 10), medios=(128, 100, 66),
                 luces=(236, 222, 190)).convert("RGBA")
    x, y = int(centro[0] - im.width / 2), int(centro[1] - alto / 2)
    sombra = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rectangle([x - 6, y + 10, x + im.width + 14, y + alto + 26], fill=(0, 0, 0, 210))
    img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(20)))
    img.alpha_composite(im, (x, y))
    d = ImageDraw.Draw(img)
    d.rectangle([x - 1, y - 1, x + im.width, y + alto], outline=DORADO + (255,), width=3)
    d.rectangle([x - 11, y - 11, x + im.width + 10, y + alto + 10], outline=DORADO + (130,), width=1)


def post():
    img = fondo_ilustrado(LAMINA, caja=CAJA, oscuridad=0.72, desenfoque=9, arriba=0.8, abajo=0.8)
    halo(img, (W / 2, 720), 540, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Archivos Prohibidos  ·  Episodio VII", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "¿De verdad huyó", fuente("titulo", 80))
    titulo_legible(img, (W / 2, 290), "un país entero?", fuente("titulo", 80))
    lamina(img, (W / 2, 698), 640)
    parrafo(img, W / 2, 1062, "Wells, sus marcianos y la noche de Orson Welles.\n30 de octubre de 1938.",
            fuente("texto_bold", 38), ancho_max=960)
    parrafo(img, W / 2, 1180, "El episodio ya está en iVoox.", fuente("cursiva", 38), color=DORADO_CLARO)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=81)


def historia():
    vw, vh = 1080, 1920
    img = fondo_ilustrado(LAMINA, tam=(vw, vh), caja=CAJA, oscuridad=0.72, desenfoque=9, arriba=0.7, abajo=0.7)
    halo(img, (vw / 2, 850), 640, fuerza=0.18)
    d = ImageDraw.Draw(img)
    d.rectangle([40, 40, vw - 40, vh - 40], outline=DORADO + (220,), width=2)
    d.rectangle([51, 51, vw - 51, vh - 51], outline=DORADO + (110,), width=1)
    rotulo(img, (vw / 2, 270), "Archivos Prohibidos  ·  Episodio VII", 28, color=DORADO_CLARO)
    titulo_legible(img, (vw / 2, 370), "La guerra", fuente("titulo", 96))
    titulo_legible(img, (vw / 2, 475), "de los mundos", fuente("titulo", 96))
    lamina(img, (vw / 2, 898), 650)
    parrafo(img, vw / 2, 1262, "¿De verdad huyó un país entero?", fuente("cursiva", 52), color=CREMA, ancho_max=900)
    logo = Image.open(MARCA / "logo.png").convert("RGBA")
    logo = logo.resize((280, int(logo.height * 280 / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, ((vw - 280) // 2, 1690 - logo.height // 2))
    return acabado(img, semilla=82)


if __name__ == "__main__":
    guardar_hq(post(), SALIDA / "2026-12-29_podcast_ep07.jpg")
    guardar_hq(historia(), SALIDA / "2026-12-27_historia_podcast_ep07.jpg")
