"""Semana del 14 al 20-12-2026 (formato v3: libro en 3D, fondo ilustrado, sin sello en las fijas).
Ya programados antes: lun 14 Licántropos (imagen v3) y mar 15 reel de Lo que yace eternamente.
Nuevos: mié 16 Lupin en orden, jue 17 reel de Hoffmann (reels_v2.py hoffmann), sáb 19 El fantasma de Canterville
y dom 20 El huésped de Drácula (CONSULTA: aún no está a la venta).
Uso: python3.13 scripts/semana_2026_12_14.py [lupin canterville huesped]
"""
from estilo import *  # noqa: F401,F403

SALIDA = RAIZ / "publicaciones" / "2026-12-14_semana"
R, N = RECURSOS, RECURSOS / "novedades"

LUPIN = [  # (portada, número, título corto, año)
    (R / "lupin1.jpg", "I", "Caballero ladrón", "1907"),
    (R / "lupin2.jpg", "II", "Contra Herlock Sholmès", ""),
    (R / "lupin3.jpg", "III", "La Aguja Hueca", "1909"),
    (N / "813_portada.jpg", "IV", "813", "1910"),
]


def lupin():
    img = fondo_ilustrado(N / "813_portada.jpg", caja=(150, 700, 1450, 2100), desenfoque=10, color=True,
                          oscuridad=0.6, arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 690), 620, fuerza=0.2)
    marco(img)
    rotulo(img, (W / 2, 112), "El Archivo Lupin", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 205), "Por dónde empezar", fuente("titulo", 88))
    titulo_legible(img, (W / 2, 298), "con Arsène Lupin", fuente("titulo", 80))
    xs = [W / 2 - 345, W / 2 - 115, W / 2 + 115, W / 2 + 345]
    for i in (3, 2, 1, 0):
        libro_3d_en(img, LUPIN[i][0], None, (xs[i] + 10, 660), 350, angulo=-22, grosor_rel=0.07)
    d = ImageDraw.Draw(img)
    for i, (_, num, tit, anio) in enumerate(LUPIN):
        rotulo(img, (xs[i], 880), num, 34, color=DORADO, espaciado=2)
        parrafo(img, xs[i], 915, tit, fuente("texto_bold", 30), ancho_max=200, interlinea=1.08)
    separador(img, W / 2, 1035, 360)
    parrafo(img, W / 2, 1065, "Los cuatro dossiers, en el orden en que Leblanc los publicó.",
            fuente("cursiva", 38), color=DORADO_CLARO, ancho_max=900)
    parrafo(img, W / 2, 1160, "Del primer robo a la primera derrota.", fuente("texto_bold", 36), ancho_max=900)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=41)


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


def canterville():
    img = fondo_ilustrado(R / "canterville.jpg", caja=(175, 840, 1200, 1480), foco=(0.5, 0.5), oscuridad=0.6,
                          desenfoque=4, arriba=0.8, abajo=0.85)
    halo(img, (330, 720), 460, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Cámara Sellada  ·  Vol. VIII", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "Un fantasma", fuente("titulo", 88))
    titulo_legible(img, (W / 2, 292), "con muy mala suerte", fuente("titulo", 80))
    libro_3d_en(img, R / "canterville.jpg", None, (318, 740), 600, angulo=-24, grosor_rel=0.05)
    velo_columna(img, [560, 450, 1020, 980])
    rotulo(img, (590, 490), "Oscar Wilde", 26, color=DORADO, anchor="lm", espaciado=4)
    parrafo(img, 590, 520, "Dublín, 1854 - París, 1900", fuente("cursiva", 32), anchor="la")
    lista_rombos(img, 600, 590, ["Su primer relato publicado, en 1887", "Una familia americana que no se asusta",
                                 "Cadenas, lamentos y una mancha de sangre", "Y Virginia, la única que escucha"],
                 fuente("texto_bold", 34))
    parrafo(img, W / 2, 1110, "Lo cómico y lo triste, en la misma casa", fuente("cursiva", 40), color=DORADO_CLARO,
            ancho_max=900)
    logo_pie(img, y=1266, ancho=210)
    return acabado(img, semilla=42)


def huesped():
    img = fondo_ilustrado(N / "el-huesped-de-dracula_portada.jpg", caja=(310, 960, 1340, 1880), foco=(0.5, 0.5),
                          oscuridad=0.6, desenfoque=1.0, arriba=0.85, abajo=0.85)
    halo(img, (W / 2, 740), 540, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Cámara Sellada  ·  Vol. XVII  ·  Próximamente", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "¿El capítulo que Stoker", fuente("titulo", 76))
    titulo_legible(img, (W / 2, 285), "arrancó de Drácula?", fuente("titulo", 80))
    libro_3d_en(img, N / "el-huesped-de-dracula_portada.jpg", None, (W / 2 + 8, 735), 600, angulo=-24,
                grosor_rel=0.035)
    parrafo(img, W / 2, 1070, "Noche de Walpurgis, cerca de Múnich.\nUna tumba en la nieve, atravesada por una estaca.",
            fuente("texto_bold", 38), ancho_max=960)
    parrafo(img, W / 2, 1180, "Seis relatos de Bram Stoker, más allá del conde.", fuente("cursiva", 36),
            color=DORADO_CLARO, ancho_max=900)
    logo_pie(img, y=1268, ancho=200)
    return acabado(img, semilla=43)


def momias():
    R3 = RECURSOS / "3d"
    fr, lo = R3 / "el-libro-de-las-momias_frente.jpg", R3 / "el-libro-de-las-momias_lomo.jpg"
    img = fondo_ilustrado(fr, caja=(100, 540, 860, 1250), foco=(0.5, 0.5), oscuridad=0.62, desenfoque=3,
                          color=True, arriba=0.8, abajo=0.85)
    halo(img, (330, 720), 460, fuerza=0.18)
    marco(img)
    rotulo(img, (W / 2, 112), "Archivo Arcano  ·  Vol. VI  ·  Tapa dura", 22, color=DORADO_CLARO)
    titulo_legible(img, (W / 2, 200), "Antes de Tutankamón", fuente("titulo", 84))
    titulo_legible(img, (W / 2, 290), "ya había maldiciones", fuente("titulo", 80))
    libro_3d_en(img, fr, lo, (318, 740), 600, angulo=-24)
    velo_columna(img, [560, 450, 1020, 980])
    rotulo(img, (590, 490), "De Heródoto a Lovecraft", 24, color=DORADO, anchor="lm", espaciado=3)
    lista_rombos(img, 600, 545, ["Heródoto y el arte de embalsamar", "Louisa May Alcott, la de Mujercitas, en 1869",
                                 "Poe, Gautier, Conan Doyle y Rider Haggard", "Lovecraft, escribiendo para Houdini"],
                 fuente("texto_bold", 34))
    parrafo(img, W / 2, 1110, "Una lámina para cada texto. Ya disponible.", fuente("cursiva", 40), color=DORADO_CLARO,
            ancho_max=900)
    logo_pie(img, y=1266, ancho=210)
    return acabado(img, semilla=44)


if __name__ == "__main__":
    import sys
    que = sys.argv[1:] or ["lupin", "canterville", "huesped", "momias"]
    if "lupin" in que:
        guardar_hq(lupin(), SALIDA / "2026-12-16_lupin_orden.jpg")
    if "canterville" in que:
        guardar_hq(canterville(), SALIDA / "2026-12-19_canterville.jpg")
    if "huesped" in que:
        guardar_hq(huesped(), SALIDA / "2026-12-20_huesped_dracula.jpg")
    if "momias" in que:
        guardar_hq(momias(), SALIDA / "2026-12-18_momias.jpg")
