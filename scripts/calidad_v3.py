"""Versión 3 (8-12-2026): el libro en 3D (frente + lomo de la cubierta real) también en las imágenes fijas,
con el sello de lacre del Gabinete. Mismo texto y mensaje que las versiones 1 y 2.
"""
from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-12-07_semana"
N = RECURSOS / "novedades"
R3 = RECURSOS / "3d"


def licantropos_v3():
    img = fondo_ilustrado(N / "el-libro-de-los-licantropos_lamina_cranach.jpg", caja=(80, 60, 1840, 2290),
                          foco=(0.55, 0.62), oscuridad=0.66, desenfoque=1.5, arriba=0.8, abajo=0.85)
    halo(img, (W / 2, 720), 560, fuerza=0.2)
    marco(img)
    rotulo(img, (W / 2, 112), "Archivo Arcano  ·  Vol. V  ·  Tapa dura", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 196), "Hay algo en el bosque", fuente("titulo", 84))
    titulo_legible(img, (W / 2, 284), "que no termina de ser un animal", fuente("titulo", 58))
    libro_3d_en(img, R3 / "el-libro-de-los-licantropos_frente.jpg", R3 / "el-libro-de-los-licantropos_lomo.jpg",
                (W / 2 + 10, 722), 680, angulo=-26)
    sello_en(img, (W / 2 + 225, 1000), 130)
    parrafo(img, W / 2, 1104, "Trece textos, de Petronio a Saki.", fuente("texto_bold", 44), ancho_max=900)
    parrafo(img, W / 2, 1170, "Antes de la luna llena y de la bala de plata.", fuente("cursiva", 38),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1268, ancho=210)
    return acabado(img, semilla=11)


def noche_difuntos_v3():
    img = fondo_ilustrado(R3 / "noche-de-difuntos_frente.jpg", caja=(130, 660, 950, 1300), foco=(0.5, 0.5),
                          desenfoque=6, color=True, oscuridad=0.5, arriba=0.8, abajo=0.85)
    halo(img, (W / 2, 720), 580, color=(232, 170, 90), fuerza=0.2)
    marco(img)
    rotulo(img, (W / 2, 112), "Cámara Sellada  ·  Edición especial", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 196), "Diecisiete puertas", fuente("titulo", 90))
    titulo_legible(img, (W / 2, 288), "que no deberían abrirse", fuente("titulo", 70))
    libro_3d_en(img, R3 / "noche-de-difuntos_frente.jpg", R3 / "noche-de-difuntos_lomo.jpg",
                (W / 2 + 12, 718), 660, angulo=-26)
    sello_en(img, (W / 2 + 222, 985), 130)
    parrafo(img, W / 2, 1082, "De Hoffmann a Gilman, 1816-1893:\nel gran siglo del relato de fantasmas.",
            fuente("texto_bold", 40), ancho_max=940)
    rotulo(img, (W / 2, 1222), "Ya disponible", 22, color=CREMA, espaciado=6)
    logo_pie(img, y=1272, ancho=200)
    return acabado(img, semilla=12)


if __name__ == "__main__":
    guardar_hq(licantropos_v3(), SALIDA / "2026-12-11_licantropos_v3.jpg")
    guardar_hq(noche_difuntos_v3(), SALIDA / "2026-12-13_noche_difuntos_v3.jpg")
