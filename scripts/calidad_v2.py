"""Versión 2 (8-12-2026) de las imágenes del 11-12 y 13-12 con el nuevo acabado de estilo.py:
ilustración a sangre de fondo, portada con volumen, halo de luz, título más grande y JPG 4:4:4.
Mismo texto y mismo mensaje que la versión 1: solo cambia la producción.
"""
from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-12-07_semana"
N = RECURSOS / "novedades"


def licantropos_v2():
    # fondo: el grabado de Cranach (lámina del libro), a sangre y en duotono
    img = fondo_ilustrado(N / "el-libro-de-los-licantropos_lamina_cranach.jpg", caja=(80, 60, 1840, 2290),
                          foco=(0.55, 0.62), oscuridad=0.64, desenfoque=1.2, arriba=0.8, abajo=0.85)
    halo(img, (W / 2, 740), 520, fuerza=0.16)
    marco(img)
    rotulo(img, (W / 2, 112), "Archivo Arcano  ·  Vol. V  ·  Tapa dura", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 196), "Hay algo en el bosque", fuente("titulo", 84))
    titulo_legible(img, (W / 2, 284), "que no termina de ser un animal", fuente("titulo", 58))
    portada_volumen(img, N / "el-libro-de-los-licantropos_portada.jpg", (W / 2 - 4, 712), 660, angulo=0)
    parrafo(img, W / 2, 1100, "Trece textos, de Petronio a Saki.", fuente("texto_bold", 44), ancho_max=900)
    parrafo(img, W / 2, 1166, "Antes de la luna llena y de la bala de plata.", fuente("cursiva", 38),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1268, ancho=210)
    return acabado(img, semilla=11)


def noche_difuntos_v2():
    # fondo: la propia ilustración de la portada (el pasillo con velas), ampliada y desenfocada
    img = fondo_ilustrado(N / "noche-de-difuntos_portada.jpg", caja=(300, 980, 1300, 1830), foco=(0.5, 0.5),
                          desenfoque=5, color=True, oscuridad=0.5, arriba=0.8, abajo=0.85)
    halo(img, (W / 2, 720), 560, color=(232, 170, 90), fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Cámara Sellada  ·  Edición especial", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 196), "Diecisiete puertas", fuente("titulo", 90))
    titulo_legible(img, (W / 2, 288), "que no deberían abrirse", fuente("titulo", 70))
    portada_volumen(img, N / "noche-de-difuntos_portada.jpg", (W / 2 - 4, 716), 650)
    parrafo(img, W / 2, 1082, "De Hoffmann a Gilman, 1816-1893:\nel gran siglo del relato de fantasmas.",
            fuente("texto_bold", 40), ancho_max=940)
    rotulo(img, (W / 2, 1222), "Ya disponible", 22, color=CREMA, espaciado=6)
    logo_pie(img, y=1272, ancho=200)
    return acabado(img, semilla=12)


if __name__ == "__main__":
    guardar_hq(licantropos_v2(), SALIDA / "2026-12-11_licantropos_v2.jpg")
    guardar_hq(noche_difuntos_v2(), SALIDA / "2026-12-13_noche_difuntos_v2.jpg")
