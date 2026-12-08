"""Semana del 7 al 13-12 rehecha en el formato nuevo (libro en 3D, fondo ilustrado, sin sello), a petición del
responsable el 8-12: «modificar todas las imágenes que ya están programadas». Mismos textos e ideas que la v1.
Los libros sin cubierta completa en el repositorio editorial llevan lomo liso del color de la tapa (lomo=None).
"""
from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-12-07_semana"
R, N, R3 = RECURSOS, RECURSOS / "novedades", RECURSOS / "3d"


def lista_rombos(img, x, y, items, f, paso=64, ancho_max=380):
    d = ImageDraw.Draw(img)
    for t in items:
        rombo(d, x, y + f.size * 0.62, 7)
        y = parrafo(img, x + 26, y, t, f, ancho_max=ancho_max, interlinea=1.18, anchor="la") + paso - f.size * 1.18
    return y


def carmilla():
    img = fondo_ilustrado(R3 / "friston_carmilla_1872.jpg", foco=(0.5, 0.4), oscuridad=0.66, desenfoque=1.2,
                          arriba=0.8, abajo=0.85)
    halo(img, (330, 720), 460, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Cámara Sellada  ·  Vol. I", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "Veinticinco años", fuente("titulo", 84))
    titulo_legible(img, (W / 2, 290), "antes que Drácula", fuente("titulo", 84))
    libro_3d_en(img, R / "carmilla.jpg", None, (318, 735), 600, angulo=-24, grosor_rel=0.06)
    # velo oscuro detrás de la columna de texto
    velo = Image.new("L", (W, H), 0)
    ImageDraw.Draw(velo).rounded_rectangle([560, 440, 1020, 960], 30, fill=150)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); capa.putalpha(velo.filter(ImageFilter.GaussianBlur(30)))
    img.alpha_composite(capa)
    rotulo(img, (590, 480), "Sheridan Le Fanu", 26, color=DORADO, anchor="lm", espaciado=4)
    parrafo(img, 590, 510, "Dublín, 1814-1873", fuente("cursiva", 32), anchor="la")
    lista_rombos(img, 600, 580, ["Por entregas en The Dark Blue, 1871-1872", "Un castillo aislado en Estiria",
                                 "La cuenta Laura, la joven que la acoge", "Carmilla, Millarca, Mircalla: el mismo nombre"],
                 fuente("texto_bold", 34))
    parrafo(img, W / 2, 1110, "La vampira que llegó antes que el conde", fuente("cursiva", 40), color=DORADO_CLARO,
            ancho_max=900)
    logo_pie(img, y=1266, ancho=210)
    return acabado(img, semilla=21)


REGALOS = [  # (portada, lomo, fondo, lector, título, línea, colección)
    (R / "lupin2.jpg", None, "Para quien echa de menos\na Sherlock Holmes", "Arsène Lupin contra Herlock Sholmès",
     "Lupin frente al detective inglés\nque no podía llamarse Sherlock.", "El Archivo Lupin  ·  Dossier II"),
    (R3 / "lo-que-yace-eternamente_frente.jpg", R3 / "lo-que-yace-eternamente_lomo.jpg",
     "Para quien quiere a Lovecraft\nen un solo libro", "Lo que yace eternamente",
     "Nueve textos, de «Dagón»\na La sombra sobre Innsmouth.", "Límite Abisal  ·  Edición especial"),
    (R / "reyamarillo.jpg", None, "Para quien busca\nlo raro de verdad", "El Rey de Amarillo",
     "Una obra de teatro que nadie\ndebería leer hasta el final.", "Límite Abisal  ·  Robert W. Chambers"),
    (R / "sauces.jpg", None, "Para quien siente\nque el bosque lo mira", "Los sauces / El wendigo",
     "Dos relatos de Blackwood en la frontera\nde lo desconocido.", "Límite Abisal  ·  Algernon Blackwood"),
]


def regalos_portada():
    img = fondo_ilustrado(R3 / "lo-que-yace-eternamente_frente.jpg", caja=(170, 440, 770, 1150), desenfoque=10,
                          color=True, oscuridad=0.55, arriba=0.8, abajo=0.85)
    halo(img, (W / 2, 700), 600, fuerza=0.2)
    marco(img)
    rotulo(img, (W / 2, 112), "Guía de regalos del Gabinete", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 205), "Un libro", fuente("titulo", 92))
    titulo_legible(img, (W / 2, 300), "para cada lector", fuente("titulo", 84))
    # cuatro libros en pie, en fila, de los laterales al centro
    pos = [(W / 2 - 330, 700, -30), (W / 2 + 330, 700, 30), (W / 2 - 112, 690, -14), (W / 2 + 112, 690, 14)]
    orden = [0, 3, 1, 2]
    for k, i in enumerate(orden):
        fr, lo = REGALOS[i][0], REGALOS[i][1]
        x, y, a = pos[k]
        libro_3d_en(img, fr, lo, (x, y), 400, angulo=a, grosor_rel=0.07)
    parrafo(img, W / 2, 960, "Cuatro lectores, cuatro piezas.", fuente("texto_bold", 44), ancho_max=900)
    parrafo(img, W / 2, 1030, "Guárdala para cuando no sepas qué regalar.", fuente("cursiva", 40),
            color=DORADO_CLARO, ancho_max=900)
    rotulo(img, (W / 2, 1160), "Desliza", 20, color=CREMA, espaciado=8)
    logo_pie(img, y=1266, ancho=210)
    return acabado(img, semilla=22)


def regalo_lector(i):
    fr, lo, lector, titulo, linea, coleccion = REGALOS[i]
    img = fondo_ilustrado(fr, caja=None, foco=(0.5, 0.6), desenfoque=12, color=True, oscuridad=0.6,
                          arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 660), 520, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), f"Lector {i + 1} de 4", 22, color=DORADO_CLARO)
    y = 190
    for l in lector.split("\n"):
        titulo_legible(img, (W / 2, y), l, fuente("titulo", 66)); y += 80
    libro_3d_en(img, fr, lo, (W / 2 + 8, 665), 560, angulo=-24, grosor_rel=0.07)
    titulo_legible(img, (W / 2, 985), titulo, fuente("titulo", 52))
    parrafo(img, W / 2, 1030, linea, fuente("cursiva", 38), ancho_max=880)
    rotulo(img, (W / 2, 1180), coleccion, 20, color=CREMA, espaciado=5)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=23 + i)


def podcast_ep06():
    img = fondo_ilustrado(N / "el-libro-de-los-licantropos_lamina_gevaudan.jpg", caja=(900, 0, 2000, 1160),
                          foco=(0.5, 0.5), oscuridad=0.62, desenfoque=1.0, arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 760), 520, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Archivos Prohibidos  ·  Episodio VI", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "El muchacho que", fuente("titulo", 84))
    titulo_legible(img, (W / 2, 290), "decía ser lobo", fuente("titulo", 84))
    rotulo(img, (W / 2, 362), "Burdeos  ·  1603", 24, color=CREMA, espaciado=8)
    libro_3d_en(img, R3 / "el-libro-de-los-licantropos_frente.jpg", R3 / "el-libro-de-los-licantropos_lomo.jpg",
                (W / 2 + 8, 740), 600, angulo=-24)
    parrafo(img, W / 2, 1090, "Los procesos reales de licantropía, de las Landas a Allariz.",
            fuente("texto_bold", 36), ancho_max=900)
    parrafo(img, W / 2, 1150, "Episodio ya disponible. Enlace en la bio.", fuente("cursiva", 36), color=DORADO_CLARO)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=31)


def otra_vuelta():
    img = fondo_ilustrado(R / "otravuelta.jpg", caja=(150, 700, 1260, 1900), desenfoque=8, color=True,
                          oscuridad=0.55, arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 700), 560, color=(232, 170, 90), fuerza=0.2)
    marco(img)
    rotulo(img, (W / 2, 112), "Cámara Sellada  ·  Henry James, 1898", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "En Nochebuena,", fuente("titulo", 88))
    titulo_legible(img, (W / 2, 292), "junto al fuego", fuente("titulo", 88))
    libro_3d_en(img, R / "otravuelta.jpg", None, (W / 2 + 8, 712), 640, angulo=-24, grosor_rel=0.05)
    parrafo(img, W / 2, 1070, "Un manuscrito. Una institutriz, dos niños\ny una casa en el campo que no está vacía.",
            fuente("texto_bold", 38), ancho_max=940)
    parrafo(img, W / 2, 1180, "Una historia de fantasmas para esta época.", fuente("cursiva", 36),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=32)


if __name__ == "__main__":
    import sys
    que = sys.argv[1:] or ["carmilla", "regalos", "podcast", "otra"]
    if "carmilla" in que:
        guardar_hq(carmilla(), SALIDA / "2026-12-08_carmilla_v3.jpg")
    if "regalos" in que:
        guardar_hq(regalos_portada(), SALIDA / "2026-12-09_regalos_1_v3.jpg")
        for i in range(4):
            guardar_hq(regalo_lector(i), SALIDA / f"2026-12-09_regalos_{i + 2}_v3.jpg")
    if "podcast" in que:
        guardar_hq(podcast_ep06(), SALIDA / "2026-12-10_podcast_ep06_v3.jpg")
    if "otra" in que:
        guardar_hq(otra_vuelta(), SALIDA / "2026-12-12_otra_vuelta_v3.jpg")
