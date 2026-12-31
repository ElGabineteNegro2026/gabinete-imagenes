"""Resto de la semana del 4 al 10-1-2027 (31-12-2026).
lun 4 historia Drácula para Reyes (12:00) · mié 6 cumpleaños de Sherlock Holmes · sáb 9 reel Objetos malditos (reels_v2.py objetos) ·
CONSULTA dom 10: El libro de las brujas.
Uso: python3 scripts/semana_2027_01_04b.py [holmes hist_dracula brujas]"""
from estilo import *  # noqa: F401,F403
from semana_2026_12_28 import ficha

SALIDA = RAIZ / "publicaciones" / "2027-01-04_semana"
IMG = RAIZ / "web" / "fichas" / "img"
R3 = RECURSOS / "3d"


def libro_ficha(img, slug, centro, alto):
    b = Image.open(IMG / f"{slug}_libro-3d.webp").convert("RGBA")
    b = b.resize((int(b.width * alto / b.height), alto), Image.LANCZOS)
    img.alpha_composite(b, (int(centro[0] - b.width / 2), int(centro[1] - b.height / 2)))


def holmes():
    img = fondo_ilustrado(RECURSOS / "lupin2.jpg", caja=(190, 270, 610, 660), oscuridad=0.35, desenfoque=5, color=True,
                          arriba=0.85, abajo=0.9)
    halo(img, (W / 2, 720), 540, fuerza=0.16)
    marco(img)
    rotulo(img, (W / 2, 112), "6 de enero  ·  Día de Reyes", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "Hoy cumple años", fuente("titulo", 84))
    titulo_legible(img, (W / 2, 292), "Sherlock Holmes", fuente("titulo", 84))
    libro_ficha(img, "arsene-lupin-contra-herlock-sholmes-el-archivo", (W / 2, 735), 690)
    parrafo(img, W / 2, 1085, "En 1906 se cruzó con Arsène Lupin.", fuente("texto_bold", 42), ancho_max=960)
    parrafo(img, W / 2, 1150, "Conan Doyle protestó, y el detective\ntuvo que cambiar de nombre.", fuente("cursiva", 38),
            color=DORADO_CLARO, ancho_max=940, interlinea=1.12)
    logo_pie(img, y=1276, ancho=190)
    return acabado(img, semilla=83)


def brujas():
    return ficha(IMG / "el-libro-de-las-brujas_lamina-goya.webp", (20, 60, 880, 1135), R3 / "el-libro-de-las-brujas_frente.jpg",
                 R3 / "el-libro-de-las-brujas_lomo.jpg", "Archivo Arcano  ·  Vol. IX  ·  Ya disponible",
                 "El inquisidor que", "no creyó en las brujas",
                 "«No hubo brujas ni embrujados en el lugar hasta\nque se comenzó a tratar y escribir de ellos.»",
                 "El libro de las brujas. Tapa dura ilustrada.", 84, oscuridad=0.5, desenfoque=1, tam=(80, 76))


def hist_dracula():
    """Franja libre y=1380-1600 para la pegatina de enlace."""
    vw, vh = 1080, 1920
    img = fondo_ilustrado(IMG / "dracula-los-manuscritos-perdidos_lamina-93.webp", tam=(vw, vh), caja=(70, 60, 830, 1280),
                          oscuridad=0.5, desenfoque=2, arriba=0.7, abajo=0.7)
    halo(img, (vw / 2, 880), 640, fuerza=0.18)
    d = ImageDraw.Draw(img)
    d.rectangle([40, 40, vw - 40, vh - 40], outline=DORADO + (220,), width=2)
    d.rectangle([51, 51, vw - 51, vh - 51], outline=DORADO + (110,), width=1)
    rotulo(img, (vw / 2, 270), "Un regalo para Reyes", 28, color=DORADO_CLARO)
    titulo_legible(img, (vw / 2, 370), "Para quien cree", fuente("titulo", 88))
    titulo_legible(img, (vw / 2, 470), "conocer Drácula", fuente("titulo", 88))
    libro_ficha(img, "dracula-los-manuscritos-perdidos", (vw / 2, 895), 690)
    parrafo(img, vw / 2, 1265, "La novela, y el final que Stoker suprimió.", fuente("cursiva", 48), color=CREMA, ancho_max=940)
    logo = Image.open(MARCA / "logo.png").convert("RGBA")
    logo = logo.resize((280, int(logo.height * 280 / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, ((vw - 280) // 2, 1690 - logo.height // 2))
    return acabado(img, semilla=85)


NOMBRES = {"hist_dracula": "2027-01-04_historia_dracula.jpg", "holmes": "2027-01-06_cumple_holmes.jpg",
           "brujas": "2027-01-10_brujas_CONSULTA.jpg"}
if __name__ == "__main__":
    import sys
    for q in sys.argv[1:] or NOMBRES:
        guardar_hq(globals()[q](), SALIDA / NOMBRES[q])
