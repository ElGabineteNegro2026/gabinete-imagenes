"""Imágenes de Instagram para la semana del 30 de noviembre al 6 de diciembre de 2026."""
from PIL import Image, ImageDraw

from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-11-30_semana"
R = RECURSOS
N = RECURSOS / "novedades"


def lista_rombos(img, x, y, items, f, paso=78, ancho_max=440):
    d = ImageDraw.Draw(img)
    for t in items:
        rombo(d, x, y + f.size * 0.62, 7)
        y = parrafo(img, x + 26, y, t, f, ancho_max=ancho_max, interlinea=1.18, anchor="la") + paso - f.size * 1.18
    return y


# ------------------------------------------------ lunes 30: reseñas (HABITUAL)
def resenas():
    img = lienzo(brillo_verde=(0.5, 0.48), intensidad=0.6, semilla=71)
    marco(img)
    rotulo(img, (W / 2, 118), "Una petición del Gabinete", 22)
    texto_dorado(img, (W / 2, 205), "Tu reseña también", fuente("titulo", 82))
    texto_dorado(img, (W / 2, 298), "es una pieza", fuente("titulo", 82))
    separador(img, W / 2, 366)
    tapas = [R / "carmilla.jpg", R / "horla.jpg", R / "lupin1.jpg", R / "granpan.jpg", R / "innsmouth.jpg"]
    xs = [W / 2 - 330, W / 2 - 165, W / 2, W / 2 + 165, W / 2 + 330]
    angs = [7, 3.5, 0, -3.5, -7]
    ys = [640, 618, 608, 618, 640]
    orden = [0, 4, 1, 3, 2]
    for i in orden:
        portada(img, tapas[i], (xs[i], ys[i]), 360, angulo=angs[i])
    parrafo(img, W / 2, 860, "¿Has leído alguno de nuestros libros?\nCuéntalo en Amazon: con unas líneas basta.",
            fuente("texto_bold", 40), ancho_max=880)
    parrafo(img, W / 2, 1000, "A otros lectores les sirve para encontrarlo.",
            fuente("cursiva", 38), color=DORADO_CLARO, ancho_max=880)
    rotulo(img, (W / 2, 1130), "Una opinión sincera, buena o mala", 20, color=CREMA, espaciado=4)
    logo_pie(img, y=1262, ancho=210)
    return img


# ------------------------------------------------ martes 1: regalo, Archivo Arcano (HABITUAL)
def regalo_arcano():
    img = lienzo(brillo_verde=(0.5, 0.5), intensidad=0.65, semilla=72)
    marco(img)
    rotulo(img, (W / 2, 118), "Archivo Arcano  ·  Tapa dura e ilustrados", 22)
    texto_dorado(img, (W / 2, 205), "Un regalo que se guarda", fuente("titulo", 78))
    separador(img, W / 2, 268)
    tapas = [R / "casas.png", R / "cultos.jpg", R / "objetos.jpg", R / "dracula.jpg"]
    pos = [(W / 2 - 160, 510), (W / 2 + 160, 510), (W / 2 - 160, 890), (W / 2 + 160, 890)]
    for t, c in zip(tapas, pos):
        portada(img, t, c, 345)
    parrafo(img, W / 2, 1095, "Cuatro piezas para la estantería de quien lee de noche.",
            fuente("cursiva", 38), color=DORADO_CLARO, ancho_max=860)
    logo_pie(img, y=1262, ancho=210)
    return img


# ------------------------------------------------ miércoles 2: Hodgson (HABITUAL)
def hodgson():
    img = lienzo(brillo_verde=(0.35, 0.5), intensidad=0.65, semilla=73)
    marco(img)
    rotulo(img, (W / 2, 118), "Límite Abisal  ·  El autor", 22)
    texto_dorado(img, (W / 2, 200), "Antes de escribir el mar,", fuente("titulo", 72))
    texto_dorado(img, (W / 2, 285), "lo navegó", fuente("titulo", 72))
    separador(img, W / 2, 350)
    portada(img, R / "hodgson_mar.jpg", (318, 715), 600)
    rotulo(img, (590, 470), "W. H. Hodgson", 26, color=DORADO, anchor="lm", espaciado=4)
    parrafo(img, 590, 500, "1877-1918", fuente("cursiva", 32), anchor="la")
    lista_rombos(img, 600, 570, [
        "Se hizo a la mar siendo adolescente",
        "Fotografió auroras, ciclones y relámpagos",
        "En 1902 le puso unas esposas a Houdini",
        "Murió en la Primera Guerra Mundial",
    ], fuente("texto_bold", 36), paso=66, ancho_max=380)
    parrafo(img, W / 2, 1100, "El mar de las tinieblas: doce relatos de horror marítimo",
            fuente("cursiva", 36), color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1262, ancho=210)
    return img


# ------------------------------------------------ jueves 3: 813 y El peligro azul, a la venta (CONSULTA)
def novedades_1():
    img = lienzo(brillo_verde=(0.5, 0.5), intensidad=0.6, semilla=74)
    marco(img)
    rotulo(img, (W / 2, 118), "Ya en el Gabinete", 24)
    texto_dorado(img, (W / 2, 205), "Dos piezas nuevas", fuente("titulo", 84))
    separador(img, W / 2, 270)
    portada(img, N / "813_portada.jpg", (W / 2 - 205, 640), 560, angulo=4)
    portada(img, N / "el-peligro-azul_portada.jpg", (W / 2 + 205, 640), 560, angulo=-4)
    parrafo(img, W / 2, 985, "Un ladrón que pierde. Un cielo que vigila.", fuente("cursiva", 42),
            color=DORADO_CLARO, ancho_max=900)
    rotulo(img, (W / 2, 1110), "Archivo Lupin  ·  Límite Abisal", 21, color=CREMA, espaciado=5)
    logo_pie(img, y=1262, ancho=210)
    return img


def novedades_2():
    img = lienzo(brillo_verde=(0.5, 0.45), intensidad=0.6, semilla=75)
    marco(img)
    rotulo(img, (W / 2, 118), "El Archivo Lupin  ·  Dossier IV", 22)
    texto_dorado(img, (W / 2, 210), "813", fuente("titulo", 120))
    separador(img, W / 2, 290)
    portada(img, N / "813_portada.jpg", (W / 2, 640), 600)
    parrafo(img, W / 2, 970, "El ladrón dirige la investigación\nde su propio caso.", fuente("texto_bold", 42), ancho_max=900)
    parrafo(img, W / 2, 1100, "Y, por primera vez, Lupin pierde.", fuente("cursiva", 40), color=DORADO_CLARO)
    logo_pie(img, y=1262, ancho=210)
    return img


def novedades_3():
    img = lienzo(brillo_verde=(0.5, 0.35), intensidad=0.6, semilla=76)
    marco(img)
    rotulo(img, (W / 2, 118), "Límite Abisal  ·  Vol. XX", 22)
    texto_dorado(img, (W / 2, 200), "El peligro azul", fuente("titulo", 92))
    separador(img, W / 2, 268)
    portada(img, N / "el-peligro-azul_portada.jpg", (W / 2, 620), 600)
    parrafo(img, W / 2, 955, "Hay terrores que vienen de abajo.\nEste viene de encima.", fuente("texto_bold", 42), ancho_max=900)
    parrafo(img, W / 2, 1090, "Primera traducción al español, hasta donde sabemos.", fuente("cursiva", 34),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1262, ancho=210)
    return img


# ------------------------------------------------ sábado 5: Lo que yace eternamente (CONSULTA)
def lo_que_yace():
    img = lienzo(brillo_verde=(0.5, 0.55), intensidad=0.65, semilla=77)
    marco(img)
    rotulo(img, (W / 2, 118), "Límite Abisal  ·  Edición especial", 22)
    texto_dorado(img, (W / 2, 200), "No está muerto", fuente("titulo", 80))
    texto_dorado(img, (W / 2, 290), "lo que yace eternamente…", fuente("titulo", 70))
    separador(img, W / 2, 356)
    portada(img, N / "lo-que-yace-eternamente_portada.jpg", (W / 2, 705), 600)
    parrafo(img, W / 2, 1040, "Completa el verso en los comentarios.", fuente("cursiva", 42), color=DORADO_CLARO)
    rotulo(img, (W / 2, 1140), "Lovecraft esencial  ·  Ya disponible", 21, color=CREMA, espaciado=5)
    logo_pie(img, y=1262, ancho=210)
    return img


# ------------------------------------------------ domingo 6: Bécquer y Pardo Bazán (HABITUAL)
def voces():
    img = lienzo(brillo_verde=(0.5, 0.5), intensidad=0.6, semilla=78)
    marco(img)
    rotulo(img, (W / 2, 118), "Una lista  ·  Lo sobrenatural en español", 22)
    texto_dorado(img, (W / 2, 205), "El miedo también", fuente("titulo", 84))
    texto_dorado(img, (W / 2, 295), "se escribe en español", fuente("titulo", 72))
    separador(img, W / 2, 360)
    portada(img, R / "becquer.jpg", (W / 2 - 215, 655), 470, angulo=4)
    portada(img, R / "resucitada.jpg", (W / 2 + 215, 655), 470, angulo=-4)
    for cx, nombre, fechas in [(W / 2 - 230, "Gustavo Adolfo Bécquer", "Sevilla, 1836 · Madrid, 1870"),
                               (W / 2 + 230, "Emilia Pardo Bazán", "La Coruña, 1851 · Madrid, 1921")]:
        parrafo(img, cx, 930, nombre, fuente("texto_bold", 38), ancho_max=440)
        parrafo(img, cx, 982, fechas, fuente("cursiva", 30), color=CREMA, ancho_max=440)
    parrafo(img, W / 2, 1090, "¿Qué autor o autora en español añadirías tú?", fuente("cursiva", 38),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1262, ancho=210)
    return img


if __name__ == "__main__":
    guardar(resenas(), SALIDA / "2026-11-30_resenas.jpg")
    guardar(regalo_arcano(), SALIDA / "2026-12-01_regalo_arcano.jpg")
    guardar(hodgson(), SALIDA / "2026-12-02_hodgson.jpg")
    guardar(novedades_1(), SALIDA / "2026-12-03_novedades_1.jpg")
    guardar(novedades_2(), SALIDA / "2026-12-03_novedades_2.jpg")
    guardar(novedades_3(), SALIDA / "2026-12-03_novedades_3.jpg")
    guardar(lo_que_yace(), SALIDA / "2026-12-05_lo_que_yace.jpg")
    guardar(voces(), SALIDA / "2026-12-06_voces.jpg")
