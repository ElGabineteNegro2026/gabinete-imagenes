"""Imágenes destacadas del blog (1600×900, apaisadas). Uso: python3 scripts/blog_destacadas.py [huesped carmilla]"""
import sys
from estilo import *  # noqa: F401,F403

BW, BH = 1600, 900
SALIDA = RAIZ / "web" / "blog" / "img"
R3, N = RECURSOS / "3d", RECURSOS / "novedades"


def filete(img, m=26):
    d = ImageDraw.Draw(img)
    d.rectangle([m, m, BW - m, BH - m], outline=DORADO + (220,), width=2)
    d.rectangle([m + 10, m + 10, BW - m - 10, BH - m - 10], outline=DORADO + (110,), width=1)


def destacada(fondo, caja, frente, lomo, rot, l1, l2, sub, semilla):
    img = fondo_ilustrado(fondo, tam=(BW, BH), caja=caja, oscuridad=0.6, desenfoque=1.5, arriba=0.5, abajo=0.6)
    halo(img, (1150, 470), 520, fuerza=0.2)
    filete(img)
    libro_3d_en(img, frente, lomo, (1160, 470), 640, angulo=-24)
    rotulo(img, (110, 250), rot, 24, color=DORADO_CLARO, anchor="lm")
    titulo_legible(img, (105, 350), l1, fuente("titulo", 84), anchor="lm")
    titulo_legible(img, (105, 450), l2, fuente("titulo", 84), anchor="lm")
    parrafo(img, 110, 530, sub, fuente("cursiva", 38), color=CREMA, ancho_max=640, anchor="la")
    return acabado(img, semilla=semilla)


def huesped():
    return destacada(N / "el-huesped-de-dracula_portada.jpg", (310, 960, 1340, 1880),
                     R3 / "el-huesped-de-dracula_frente.jpg", R3 / "el-huesped-de-dracula_lomo.jpg",
                     "Expedientes  ·  Bram Stoker", "El capítulo perdido", "de Drácula",
                     "Una tumba en la nieve, una noche de Walpurgis y un misterio de 1914.", 61)


def carmilla():
    return destacada(R3 / "friston_carmilla_1872.jpg", None,
                     R3 / "carmilla-bibliotheca-arcana_frente.jpg", R3 / "carmilla-bibliotheca-arcana_lomo.jpg",
                     "Piezas rescatadas  ·  Le Fanu, 1872", "Carmilla, la vampira", "antes de Drácula",
                     "Veinticinco años antes que el conde, hubo una huésped en Estiria.", 62)


def guerra():
    return destacada(N / "la-guerra-de-los-mundos_lamina_windsor.jpg", None,
                     R3 / "la-guerra-de-los-mundos_frente.jpg", R3 / "la-guerra-de-los-mundos_lomo.jpg",
                     "Piezas rescatadas  ·  H. G. Wells, 1897", "El dibujante que Wells", "corrigió en su novela",
                     "Warwick Goble dibujó los primeros trípodes. Al autor no le convencieron.", 63)


if __name__ == "__main__":
    SALIDA.mkdir(parents=True, exist_ok=True)
    for n in sys.argv[1:] or ["huesped", "carmilla"]:
        im = globals()[n]()
        guardar_hq(im.crop((0, 0, BW, BH)), SALIDA / f"{n}_destacada.jpg")
        print("ok", n)
