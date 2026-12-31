"""Semana del 28-12-2026 al 3-1-2027 (formato v3: libro en 3D, fondo ilustrado, sin sello en las fijas).
lun 28 reel El Rey de Amarillo (reels_v2.py amarillo) · mié 30 reel ¿Cuál abrirías? (reels_v2.py puertas) ·
vie 1 La guerra de los mundos (ya programada) · sáb 2 En las montañas de la locura ·
CONSULTA: El fantasma de la Ópera (dom 3) y Bajo la luz roja (semana siguiente). Historias con enlace: Licántropos y Momias.
Uso: python3 scripts/semana_2026_12_28.py [montanas fantasma luzroja hist_licantropos hist_momias]
"""
from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-12-28_semana"
R, N, R3 = RECURSOS, RECURSOS / "novedades", RECURSOS / "3d"


def ficha(fondo, caja, frente, lomo, rot, l1, l2, texto, cierre, semilla, oscuridad=0.6, desenfoque=2, grosor=0.05,
          tam=(80, 80), alto=600):
    img = fondo_ilustrado(fondo, caja=caja, oscuridad=oscuridad, desenfoque=desenfoque, arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 735), 540, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), rot, 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), l1, fuente("titulo", tam[0]))
    titulo_legible(img, (W / 2, 290), l2, fuente("titulo", tam[1]))
    libro_3d_en(img, frente, lomo, (W / 2 + 8, 735), alto, angulo=-24, grosor_rel=None if lomo else grosor)
    parrafo(img, W / 2, 1070, texto, fuente("texto_bold", 38), ancho_max=960)
    parrafo(img, W / 2, 1185, cierre, fuente("cursiva", 38), color=DORADO_CLARO, ancho_max=940)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=semilla)


def montanas():
    return ficha(R / "montanas.jpg", (300, 700, 1105, 1880), R / "montanas.jpg", None,
                 "Lovecraft  ·  Escrita en 1931", "La rechazaron", "por demasiado larga",
                 "Tardó casi cinco años en publicarse.\nHoy es un clásico del horror cósmico.",
                 "En las montañas de la locura", 71, oscuridad=0.45)


def fantasma():
    return ficha(R3 / "el-fantasma-de-la-opera_frente.jpg", (70, 320, 470, 780), R3 / "el-fantasma-de-la-opera_frente.jpg", None,
                 "Archivo Arcano  ·  Vol. VIII  ·  Ya disponible", "Bajo la Ópera de París", "hay agua de verdad",
                 "El fantasma de la Ópera, de Gaston Leroux,\ncon las ilustraciones de André Castaigne.",
                 "Tapa dura. Traducción nueva.", 72, desenfoque=7, grosor=0.12)


def luzroja():
    return ficha(N / "bajo-la-luz-roja_portada.jpg", (135, 380, 490, 730), N / "bajo-la-luz-roja_portada.jpg", None,
                 "Cámara Sellada  ·  Vol. XVIII  ·  Ya disponible", "Sin fantasmas.", "Y da más miedo.",
                 "Bajo la luz roja. Cuentos crueles,\nde Maurice Level.",
                 "Un autor del Grand-Guignol de París.", 73, desenfoque=6)


def historia(slug, lamina, caja, rot, l1, l2, sub):
    """1080x1920; franja libre y=1380-1600 para la pegatina de enlace."""
    vw, vh = 1080, 1920
    img = fondo_ilustrado(lamina, tam=(vw, vh), caja=caja, oscuridad=0.6, desenfoque=3, arriba=0.7, abajo=0.7)
    halo(img, (vw / 2, 860), 640, fuerza=0.18)
    d = ImageDraw.Draw(img)
    d.rectangle([40, 40, vw - 40, vh - 40], outline=DORADO + (220,), width=2)
    d.rectangle([51, 51, vw - 51, vh - 51], outline=DORADO + (110,), width=1)
    rotulo(img, (vw / 2, 270), rot, 28, color=DORADO_CLARO)
    titulo_legible(img, (vw / 2, 370), l1, fuente("titulo", 88))
    titulo_legible(img, (vw / 2, 470), l2, fuente("titulo", 88))
    libro_3d_en(img, R3 / f"{slug}_frente.jpg", R3 / f"{slug}_lomo.jpg", (vw / 2 + 8, 895), 620, angulo=-24)
    parrafo(img, vw / 2, 1265, sub, fuente("cursiva", 48), color=CREMA, ancho_max=900)
    logo = Image.open(MARCA / "logo.png").convert("RGBA")
    logo = logo.resize((280, int(logo.height * 280 / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, ((vw - 280) // 2, 1690 - logo.height // 2))
    return acabado(img, semilla=74)


def hist_licantropos():
    return historia("el-libro-de-los-licantropos", N / "el-libro-de-los-licantropos_lamina_cranach.jpg", (80, 60, 1840, 2290),
                    "Un regalo para Reyes", "Para quien mira", "la luna llena", "Trece textos, de Petronio a Saki.")


def hist_momias():
    return historia("el-libro-de-las-momias", N / "el-libro-de-las-momias_lamina_roberts.jpg", None,
                    "Un regalo para Reyes", "Para quien abriría", "el sarcófago", "Doce textos, de Heródoto a Lovecraft.")


NOMBRES = {"montanas": "2027-01-02_montanas.jpg", "fantasma": "2027-01-03_fantasma_opera_CONSULTA.jpg",
           "luzroja": "2027-01-05_luz_roja_CONSULTA.jpg", "hist_licantropos": "2026-12-29_historia_licantropos.jpg",
           "hist_momias": "2027-01-03_historia_momias_v2.jpg"}

if __name__ == "__main__":
    import sys
    for q in sys.argv[1:] or NOMBRES:
        guardar_hq(globals()[q](), SALIDA / NOMBRES[q])
