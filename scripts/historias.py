"""Historias (1080x1920) para llenar los destacados del perfil: una por colección, el podcast y las reseñas.

Dejan libre la franja y=1380-1600 para la pegatina de enlace que se añade en Buffer (metadata.instagram.link)
o a mano en la app.
"""
from PIL import ImageDraw

import estilo
from estilo import CREMA, DORADO, DORADO_CLARO, RAIZ, RECURSOS, fuente, parrafo, rombo, rotulo, texto_dorado
from reels import VW, fondo_vertical, logo_v, marco_v, pegar_centrado, portada_img

SALIDA = RAIZ / "perfil" / "historias"
R, N = RECURSOS, RECURSOS / "novedades"


def coleccion(semilla, numero, nombre, lema, tapas):
    img = fondo_vertical(semilla, intensidad=0.65)
    marco_v(img)
    rotulo(img, (VW / 2, 250), f"Sala {numero}  ·  Colección", 30)
    texto_dorado(img, (VW / 2, 350), nombre, fuente("titulo", 104))
    parrafo(img, VW / 2, 425, lema, fuente("cursiva", 54), color=DORADO_CLARO, ancho_max=900)
    xs, angs = [VW / 2 - 250, VW / 2 + 250, VW / 2], [6, -6, 0]
    for t, x, a in zip(tapas, xs, angs):
        cap = portada_img(t, 640)
        if a:
            cap = cap.rotate(a, resample=3, expand=True)
        pegar_centrado(img, cap, x, 920 if a else 900)
    rotulo(img, (VW / 2, 1330), "Toca el enlace", 26, color=CREMA, espaciado=6)
    logo_v(img, y=1700, ancho=320)
    return img


def podcast():
    img = fondo_vertical(105, intensidad=0.65)
    marco_v(img)
    rotulo(img, (VW / 2, 250), "El podcast del Gabinete", 30)
    texto_dorado(img, (VW / 2, 360), "Archivos", fuente("titulo", 120))
    texto_dorado(img, (VW / 2, 480), "Prohibidos", fuente("titulo", 120))
    eps = [("I", "El libro que no debía existir"), ("II", "Mareas negras"),
           ("III", "La casa que estaba viva"), ("IV", "Las casas malditas"), ("V", "El expediente Drácula")]
    d = ImageDraw.Draw(img)
    y = 640
    for num, tit in eps:
        rotulo(img, (180, y), num, 34, anchor="lm", espaciado=2)
        d.text((280, y), tit, font=fuente("texto_bold", 52), fill=CREMA, anchor="lm")
        y += 120
        d.line([(180, y - 60), (VW - 180, y - 60)], fill=DORADO + (90,), width=1)
    parrafo(img, VW / 2, 1240, "En iVoox y en tu aplicación de pódcast.", fuente("cursiva", 46), color=DORADO_CLARO)
    logo_v(img, y=1700, ancho=320)
    return img


def resenas():
    img = fondo_vertical(106, intensidad=0.65)
    marco_v(img)
    rotulo(img, (VW / 2, 250), "Una petición del Gabinete", 30)
    texto_dorado(img, (VW / 2, 360), "Tu reseña", fuente("titulo", 120))
    texto_dorado(img, (VW / 2, 480), "también es una pieza", fuente("titulo", 84))
    d = ImageDraw.Draw(img)
    rombo(d, VW / 2, 580, 12)
    parrafo(img, VW / 2, 650, "¿Has leído alguno de nuestros libros?", fuente("texto_bold", 56), ancho_max=900)
    parrafo(img, VW / 2, 790, "Cuéntalo en Amazon, en su ficha:\ncon unas líneas basta.\nBuena o mala, pero sincera.",
            fuente("texto", 52), ancho_max=900)
    parrafo(img, VW / 2, 1060, "A otros lectores les sirve\npara encontrar su próximo libro.", fuente("cursiva", 50),
            color=DORADO_CLARO, ancho_max=900)
    logo_v(img, y=1700, ancho=320)
    return img


HISTORIAS = {
    "camara_sellada": lambda: coleccion(101, "I", "Cámara Sellada", "Para los enigmas",
                                        [R / "carmilla.jpg", R / "horla.jpg", R / "otravuelta.jpg"]),
    "limite_abisal": lambda: coleccion(102, "II", "Límite Abisal", "Para lo inexplicable",
                                       [R / "montanas.jpg", R / "hodgson_mar.jpg", R / "innsmouth.jpg"]),
    "archivo_arcano": lambda: coleccion(103, "III", "Archivo Arcano", "Para las piezas de colección",
                                        [R / "casas.png", R / "objetos.jpg", R / "dracula.jpg"]),
    "archivo_lupin": lambda: coleccion(104, "IV", "Archivo Lupin", "Para el ingenio",
                                       [R / "lupin1.jpg", R / "lupin3.jpg", N / "813_portada.jpg"]),
    "podcast": podcast,
    "resenas": resenas,
}

if __name__ == "__main__":
    for i, (nombre, f) in enumerate(HISTORIAS.items(), 1):
        estilo.guardar(f(), SALIDA / f"historia_{i}_{nombre}.jpg")
