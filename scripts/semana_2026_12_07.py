"""Imágenes de Instagram para la semana del 7 al 13 de diciembre de 2026.

El lunes 7 es el reel de Archivo Arcano (ya generado con reels.py y programado).
"""
from PIL import ImageDraw

from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-12-07_semana"
R = RECURSOS
N = RECURSOS / "novedades"


def lista_rombos(img, x, y, items, f, paso=78, ancho_max=440):
    d = ImageDraw.Draw(img)
    for t in items:
        rombo(d, x, y + f.size * 0.62, 7)
        y = parrafo(img, x + 26, y, t, f, ancho_max=ancho_max, interlinea=1.18, anchor="la") + paso - f.size * 1.18
    return y


# ------------------------------------------------ martes 8: Carmilla (HABITUAL, curiosidad)
def carmilla():
    img = lienzo(brillo_verde=(0.35, 0.5), intensidad=0.6, semilla=81)
    marco(img)
    rotulo(img, (W / 2, 118), "Cámara Sellada  ·  Vol. I", 22)
    texto_dorado(img, (W / 2, 200), "Veinticinco años", fuente("titulo", 80))
    texto_dorado(img, (W / 2, 288), "antes que Drácula", fuente("titulo", 80))
    separador(img, W / 2, 352)
    portada(img, R / "carmilla.jpg", (318, 715), 600)
    rotulo(img, (590, 470), "Sheridan Le Fanu", 26, color=DORADO, anchor="lm", espaciado=4)
    parrafo(img, 590, 500, "Dublín, 1814-1873", fuente("cursiva", 32), anchor="la")
    lista_rombos(img, 600, 570, [
        "Por entregas en The Dark Blue, 1871-1872",
        "Un castillo aislado en Estiria",
        "La cuenta Laura, la joven que la acoge",
        "Carmilla, Millarca, Mircalla: el mismo nombre",
    ], fuente("texto_bold", 34), paso=64, ancho_max=380)
    parrafo(img, W / 2, 1100, "La vampira que llegó antes que el conde",
            fuente("cursiva", 38), color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1262, ancho=210)
    return img


# ------------------------------------------------ miércoles 9: guía de regalos (HABITUAL, carrusel)
def regalos_portada():
    img = lienzo(brillo_verde=(0.5, 0.5), intensidad=0.65, semilla=82)
    marco(img)
    rotulo(img, (W / 2, 118), "Guía de regalos del Gabinete", 22)
    texto_dorado(img, (W / 2, 205), "Un libro", fuente("titulo", 88))
    texto_dorado(img, (W / 2, 300), "para cada lector", fuente("titulo", 80))
    separador(img, W / 2, 366)
    tapas = [R / "lupin2.jpg", N / "lo-que-yace-eternamente_portada.jpg", R / "reyamarillo.jpg", R / "sauces.jpg"]
    xs = [W / 2 - 300, W / 2 - 100, W / 2 + 100, W / 2 + 300]
    angs = [6, 2, -2, -6]
    ys = [690, 670, 670, 690]
    for i in [0, 3, 1, 2]:
        portada(img, tapas[i], (xs[i], ys[i]), 390, angulo=angs[i])
    parrafo(img, W / 2, 935, "Cuatro lectores, cuatro piezas.", fuente("texto_bold", 42), ancho_max=900)
    parrafo(img, W / 2, 1010, "Guárdala para cuando no sepas qué regalar.", fuente("cursiva", 38),
            color=DORADO_CLARO, ancho_max=900)
    rotulo(img, (W / 2, 1140), "Desliza", 20, color=CREMA, espaciado=8)
    logo_pie(img, y=1262, ancho=210)
    return img


def regalo_lector(semilla, numero, lector, ruta, titulo, linea, coleccion):
    img = lienzo(brillo_verde=(0.5, 0.45), intensidad=0.6, semilla=semilla)
    marco(img)
    rotulo(img, (W / 2, 118), f"Lector {numero} de 4", 22)
    parrafo(img, W / 2, 160, lector, fuente("titulo", 62), color=DORADO_CLARO, ancho_max=900, interlinea=1.15)
    separador(img, W / 2, 340)
    portada(img, ruta, (W / 2, 640), 520)
    texto_dorado(img, (W / 2, 950), titulo, fuente("titulo", 50))
    parrafo(img, W / 2, 1000, linea, fuente("cursiva", 36), ancho_max=880)
    rotulo(img, (W / 2, 1160), coleccion, 20, color=CREMA, espaciado=5)
    logo_pie(img, y=1262, ancho=210)
    return img


def regalos():
    return [
        regalos_portada(),
        regalo_lector(83, 1, "Para quien echa de menos\na Sherlock Holmes", R / "lupin2.jpg",
                      "Arsène Lupin contra Herlock Sholmès",
                      "Lupin frente al detective inglés\nque no podía llamarse Sherlock.", "El Archivo Lupin  ·  Dossier II"),
        regalo_lector(84, 2, "Para quien quiere a Lovecraft\nen un solo libro", N / "lo-que-yace-eternamente_portada.jpg",
                      "Lo que yace eternamente",
                      "Nueve textos, de «Dagón»\na La sombra sobre Innsmouth.", "Límite Abisal  ·  Edición especial"),
        regalo_lector(85, 3, "Para quien busca\nlo raro de verdad", R / "reyamarillo.jpg",
                      "El Rey de Amarillo",
                      "Una obra de teatro que nadie\ndebería leer hasta el final.", "Límite Abisal  ·  Robert W. Chambers"),
        regalo_lector(86, 4, "Para quien siente\nque el bosque lo mira", R / "sauces.jpg",
                      "Los sauces / El wendigo",
                      "Dos relatos de Blackwood en la frontera\nde lo desconocido.", "Límite Abisal  ·  Algernon Blackwood"),
    ]


# ------------------------------------------------ viernes 11: El libro de los licántropos (CONSULTA)
def licantropos():
    img = lienzo(brillo_verde=(0.5, 0.5), intensidad=0.6, semilla=87)
    marco(img)
    rotulo(img, (W / 2, 118), "Archivo Arcano  ·  Vol. V  ·  Tapa dura", 22)
    texto_dorado(img, (W / 2, 200), "Hay algo en el bosque", fuente("titulo", 72))
    texto_dorado(img, (W / 2, 282), "que no termina de ser un animal", fuente("titulo", 54))
    separador(img, W / 2, 344)
    portada(img, N / "el-libro-de-los-licantropos_portada.jpg", (W / 2, 690), 590)
    parrafo(img, W / 2, 1020, "Trece textos, de Petronio a Saki.", fuente("texto_bold", 40), ancho_max=900)
    parrafo(img, W / 2, 1090, "Antes de la luna llena y de la bala de plata.", fuente("cursiva", 36),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1262, ancho=210)
    return img


# ------------------------------------------------ sábado 12: Otra vuelta de tuerca (HABITUAL, libro)
def otra_vuelta():
    img = lienzo(brillo_verde=(0.5, 0.42), intensidad=0.6, semilla=88)
    marco(img)
    rotulo(img, (W / 2, 118), "Cámara Sellada  ·  Henry James, 1898", 22)
    texto_dorado(img, (W / 2, 200), "En Nochebuena,", fuente("titulo", 82))
    texto_dorado(img, (W / 2, 290), "junto al fuego", fuente("titulo", 82))
    separador(img, W / 2, 356)
    portada(img, R / "otravuelta.jpg", (W / 2, 690), 570)
    parrafo(img, W / 2, 1010, "Un manuscrito. Una institutriz, dos niños\ny una casa en el campo que no está vacía.",
            fuente("texto_bold", 36), ancho_max=920)
    parrafo(img, W / 2, 1120, "Una historia de fantasmas para esta época.", fuente("cursiva", 34),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1262, ancho=210)
    return img


# ------------------------------------------------ domingo 13: Noche de difuntos (CONSULTA)
def noche_difuntos():
    img = lienzo(brillo_verde=(0.5, 0.55), intensidad=0.65, semilla=89)
    marco(img)
    rotulo(img, (W / 2, 118), "Cámara Sellada  ·  Edición especial", 22)
    texto_dorado(img, (W / 2, 200), "Diecisiete puertas", fuente("titulo", 80))
    texto_dorado(img, (W / 2, 288), "que no deberían abrirse", fuente("titulo", 64))
    separador(img, W / 2, 352)
    portada(img, N / "noche-de-difuntos_portada.jpg", (W / 2, 690), 580)
    parrafo(img, W / 2, 1015, "De Hoffmann a Gilman, 1816-1893:\nel gran siglo del relato de fantasmas.",
            fuente("texto_bold", 36), ancho_max=920)
    rotulo(img, (W / 2, 1150), "Ya disponible", 21, color=CREMA, espaciado=6)
    logo_pie(img, y=1262, ancho=210)
    return img


if __name__ == "__main__":
    guardar(carmilla(), SALIDA / "2026-12-08_carmilla.jpg")
    for i, im in enumerate(regalos(), 1):
        guardar(im, SALIDA / f"2026-12-09_regalos_{i}.jpg")
    guardar(licantropos(), SALIDA / "2026-12-11_licantropos.jpg")
    guardar(otra_vuelta(), SALIDA / "2026-12-12_otra_vuelta.jpg")
    guardar(noche_difuntos(), SALIDA / "2026-12-13_noche_difuntos.jpg")
