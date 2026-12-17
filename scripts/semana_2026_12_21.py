"""Semana del 21 al 27-12-2026 (formato v3: libro en 3D, fondo ilustrado, sin sello en las fijas).
lun 21 El huésped de Drácula, ya disponible (CONSULTA) · mar 22 reel de Makt myrkranna (reels_v2.py makt) ·
mié 23 reseñas (encargo del 20-11) · jue 24 Nochebuena: Maese Pérez el organista (Bécquer) ·
sáb 26 La guerra de los mundos (CONSULTA) · dom 27 lista: clásicos para leer en una noche.
Uso: python3 scripts/semana_2026_12_21.py [huesped resenas maese guerra noche]
"""
from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-12-21_semana"
R, N, R3 = RECURSOS, RECURSOS / "novedades", RECURSOS / "3d"


def lista_rombos(img, x, y, items, f, paso=64, ancho_max=380):
    d = ImageDraw.Draw(img)
    for t in items:
        rombo(d, x, y + f.size * 0.62, 7)
        y = parrafo(img, x + 26, y, t, f, ancho_max=ancho_max, interlinea=1.18, anchor="la") + paso - f.size * 1.18
    return y


def velo_columna(img, caja, fuerza=150):
    velo = Image.new("L", (W, H), 0)
    ImageDraw.Draw(velo).rounded_rectangle(caja, 30, fill=fuerza)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); capa.putalpha(velo.filter(ImageFilter.GaussianBlur(30)))
    img.alpha_composite(capa)


def huesped():
    fr, lo = R3 / "el-huesped-de-dracula_frente.jpg", R3 / "el-huesped-de-dracula_lomo.jpg"
    img = fondo_ilustrado(N / "el-huesped-de-dracula_portada.jpg", caja=(310, 960, 1340, 1880), foco=(0.5, 0.5),
                          oscuridad=0.6, desenfoque=1.0, arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 740), 540, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Cámara Sellada  ·  Vol. XVII  ·  Ya disponible", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "¿El capítulo que Stoker", fuente("titulo", 76))
    titulo_legible(img, (W / 2, 285), "arrancó de Drácula?", fuente("titulo", 80))
    libro_3d_en(img, fr, lo, (W / 2 + 8, 735), 600, angulo=-24)
    parrafo(img, W / 2, 1070, "Noche de Walpurgis, cerca de Múnich.\nUna tumba en la nieve, atravesada por una estaca.",
            fuente("texto_bold", 38), ancho_max=960)
    parrafo(img, W / 2, 1180, "Seis relatos de Bram Stoker, más allá del conde.", fuente("cursiva", 36),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=51)


TAPAS = [  # las cuatro tapas duras ilustradas de diciembre
    ("noche-de-difuntos", "Noche de difuntos"),
    ("lo-que-yace-eternamente", "Lo que yace eternamente"),
    ("el-libro-de-los-licantropos", "El libro de los licántropos"),
    ("el-libro-de-las-momias", "El libro de las momias"),
]


def resenas():
    img = fondo_ilustrado(R3 / "noche-de-difuntos_frente.jpg", caja=(130, 660, 950, 1300), desenfoque=12,
                          oscuridad=0.66, arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 640), 620, fuerza=0.2)
    marco(img)
    rotulo(img, (W / 2, 112), "Una petición del Gabinete", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 205), "Cuando cierres", fuente("titulo", 92))
    titulo_legible(img, (W / 2, 300), "el libro, cuéntalo", fuente("titulo", 84))
    xs = [W / 2 - 345, W / 2 - 115, W / 2 + 115, W / 2 + 345]
    for i in (3, 2, 1, 0):
        s = TAPAS[i][0]
        libro_3d_en(img, R3 / f"{s}_frente.jpg", R3 / f"{s}_lomo.jpg", (xs[i] + 10, 655), 360, angulo=-22)
    separador(img, W / 2, 890, 360)
    parrafo(img, W / 2, 925, "Unas líneas en Amazon bastan.\nA otro lector le sirven para encontrar su próxima pieza.",
            fuente("texto_bold", 38), ancho_max=960)
    parrafo(img, W / 2, 1120, "Una opinión sincera, buena o mala.", fuente("cursiva", 42), color=DORADO_CLARO,
            ancho_max=900)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=52)


def maese():
    tapa = R / "cruz_diablo.jpg"
    img = fondo_ilustrado(tapa, caja=(260, 820, 1150, 1450), foco=(0.5, 0.5), oscuridad=0.62, desenfoque=4,
                          arriba=0.8, abajo=0.85)
    halo(img, (330, 720), 460, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Bécquer  ·  Sevilla  ·  Nochebuena", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "El órgano que tocó", fuente("titulo", 86))
    titulo_legible(img, (W / 2, 292), "en la Misa del Gallo", fuente("titulo", 80))
    libro_3d_en(img, tapa, None, (318, 740), 600, angulo=-24, grosor_rel=0.05)
    velo_columna(img, [560, 450, 1020, 1000])
    rotulo(img, (590, 490), "Maese Pérez, el organista", 24, color=DORADO, anchor="lm", espaciado=3)
    parrafo(img, 590, 520, "Gustavo Adolfo Bécquer, 1861", fuente("cursiva", 32), anchor="la")
    lista_rombos(img, 600, 590, ["El convento de Santa Inés, en Sevilla", "Un organista ciego que toca como nadie",
                                 "Un rival que quiere su sitio", "Y un órgano que no se calla"],
                 fuente("texto_bold", 34))
    parrafo(img, W / 2, 1110, "Una historia de fantasmas para esta noche", fuente("cursiva", 40), color=DORADO_CLARO,
            ancho_max=900)
    logo_pie(img, y=1266, ancho=210)
    return acabado(img, semilla=53)


def guerra():
    fr, lo = R3 / "la-guerra-de-los-mundos_frente.jpg", R3 / "la-guerra-de-los-mundos_lomo.jpg"
    img = fondo_ilustrado(N / "la-guerra-de-los-mundos_lamina_marciano.jpg", foco=(0.5, 0.45), oscuridad=0.66,
                          desenfoque=2, arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 720), 560, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Archivo Arcano  ·  Vol. VII  ·  Tapa dura", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "«Nadie habría creído…»", fuente("titulo", 80))
    parrafo(img, W / 2, 262, "que este mundo estaba siendo observado.", fuente("cursiva", 44), color=CREMA,
            ancho_max=960)
    libro_3d_en(img, fr, lo, (W / 2 + 8, 745), 600, angulo=-24)
    parrafo(img, W / 2, 1075, "La guerra de los mundos, de H. G. Wells,\ncon las dieciséis láminas de Warwick Goble (1897).",
            fuente("texto_bold", 38), ancho_max=980)
    parrafo(img, W / 2, 1185, "Traducción nueva, texto íntegro.", fuente("cursiva", 38), color=DORADO_CLARO,
            ancho_max=900)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=54)


NOCHE = [  # (portada, título corto, año)
    (R3 / "la-leyenda-de-sleepy-hollow_frente.jpg", "Sleepy\nHollow", "1820"),
    (R / "casa_cerebro.jpg", "La casa\ny el cerebro", "1859"),
    (R / "jekyll.jpg", "Jekyll\ny Hyde", "1886"),
    (R3 / "el-gran-dios-pan_frente.jpg", "El gran\ndios Pan", "1894"),
]
LOMOS = {0: R3 / "la-leyenda-de-sleepy-hollow_lomo.jpg", 3: R3 / "el-gran-dios-pan_lomo.jpg"}  # cubiertas del 17-12


def noche():
    img = fondo_ilustrado(R / "casa_cerebro.jpg", caja=(330, 1050, 1080, 1480), desenfoque=10, oscuridad=0.62,
                          arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 690), 620, fuerza=0.2)
    marco(img)
    rotulo(img, (W / 2, 112), "Entre Navidad y Reyes", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 205), "Para leer", fuente("titulo", 92))
    titulo_legible(img, (W / 2, 298), "en una sola noche", fuente("titulo", 84))
    xs = [W / 2 - 345, W / 2 - 115, W / 2 + 115, W / 2 + 345]
    for i in (3, 2, 1, 0):
        libro_3d_en(img, NOCHE[i][0], LOMOS.get(i), (xs[i] + 10, 660), 350, angulo=-22,
                    grosor_rel=None if i in LOMOS else 0.05)
    for i, (_, tit, anio) in enumerate(NOCHE):
        rotulo(img, (xs[i], 880), anio, 30, color=DORADO, espaciado=2)
        parrafo(img, xs[i], 912, tit, fuente("texto_bold", 32), ancho_max=210, interlinea=1.05)
    separador(img, W / 2, 1035, 360)
    parrafo(img, W / 2, 1065, "Cuatro clásicos breves.", fuente("texto_bold", 40), ancho_max=940)
    parrafo(img, W / 2, 1125, "Se empiezan después de cenar\ny se terminan antes de que se apague la vela.",
            fuente("cursiva", 38), color=DORADO_CLARO, ancho_max=960)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=55)


if __name__ == "__main__":
    import sys
    que = sys.argv[1:] or ["huesped", "resenas", "maese", "guerra", "noche"]
    nombres = {"huesped": "2026-12-21_huesped_dracula.jpg", "resenas": "2026-12-23_resenas.jpg",
               "maese": "2026-12-24_maese_perez.jpg", "guerra": "2026-12-26_guerra_mundos.jpg",
               "noche": "2026-12-27_una_noche.jpg"}
    for q in que:
        guardar_hq(globals()[q](), SALIDA / nombres[q])
