"""Lanzamiento de El tapón de cristal (Archivo Lupin, Dossier V). CONSULTA. Reel: reels_v2.py tapon.
Uso: python3 scripts/semana_2027_01_04.py [tapon hist_tapon]"""
from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2027-01-04_semana"
TAPA = RECURSOS / "novedades" / "el-tapon-de-cristal_portada.jpg"
LIBRO = RAIZ / "web" / "fichas" / "img" / "el-tapon-de-cristal_libro-3d.webp"  # con su lomo real
ARTE = (560, 715, 1600, 1860)  # solo la ilustración, sin rótulos


def libro_real(img, centro, alto):
    b = Image.open(LIBRO).convert("RGBA")
    b = b.resize((int(b.width * alto / b.height), alto), Image.LANCZOS)
    img.alpha_composite(b, (int(centro[0] - b.width / 2), int(centro[1] - b.height / 2)))


def tapon():
    img = fondo_ilustrado(TAPA, caja=ARTE, foco=(0.5, 0.4), oscuridad=0.45, desenfoque=5, color=True, arriba=0.85, abajo=0.9)
    halo(img, (W / 2, 720), 540, fuerza=0.16)
    marco(img)
    rotulo(img, (W / 2, 112), "Archivo Lupin  ·  Dossier V  ·  Ya disponible", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "Un objeto sin valor.", fuente("titulo", 84))
    titulo_legible(img, (W / 2, 290), "Una cabeza en juego.", fuente("titulo", 78))
    libro_real(img, (W / 2, 735), 690)
    parrafo(img, W / 2, 1085, "El tapón de cristal, de Maurice Leblanc.", fuente("texto_bold", 42), ancho_max=960)
    parrafo(img, W / 2, 1150, "La aventura en la que Arsène Lupin\nva siempre un paso por detrás.", fuente("cursiva", 38),
            color=DORADO_CLARO, ancho_max=940, interlinea=1.12)
    logo_pie(img, y=1276, ancho=190)
    return acabado(img, semilla=81)


def hist_tapon():
    vw, vh = 1080, 1920
    img = fondo_ilustrado(TAPA, tam=(vw, vh), caja=ARTE, foco=(0.42, 0.5), oscuridad=0.5, desenfoque=6, color=True, arriba=0.7, abajo=0.8)
    halo(img, (vw / 2, 880), 640, fuerza=0.16)
    d = ImageDraw.Draw(img)
    d.rectangle([40, 40, vw - 40, vh - 40], outline=DORADO + (220,), width=2)
    d.rectangle([51, 51, vw - 51, vh - 51], outline=DORADO + (110,), width=1)
    rotulo(img, (vw / 2, 270), "Archivo Lupin  ·  Dossier V", 28, color=DORADO_CLARO)
    titulo_legible(img, (vw / 2, 370), "¿Quién le roba", fuente("titulo", 92))
    titulo_legible(img, (vw / 2, 475), "a Arsène Lupin?", fuente("titulo", 92))
    libro_real(img, (vw / 2, 900), 680)
    parrafo(img, vw / 2, 1270, "Empieza a leerlo en nuestra web.", fuente("cursiva", 50), color=CREMA, ancho_max=900)
    logo = Image.open(MARCA / "logo.png").convert("RGBA")
    logo = logo.resize((280, int(logo.height * 280 / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, ((vw - 280) // 2, 1690 - logo.height // 2))
    return acabado(img, semilla=82)


NOMBRES = {"tapon": "2027-01-07_tapon_cristal_CONSULTA.jpg", "hist_tapon": "2027-01-08_historia_tapon_CONSULTA.jpg"}
if __name__ == "__main__":
    import sys
    for q in sys.argv[1:] or NOMBRES:
        guardar_hq(globals()[q](), SALIDA / NOMBRES[q])
