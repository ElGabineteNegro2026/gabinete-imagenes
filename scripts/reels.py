"""Reels verticales (1080x1920, 30 fps, MP4 H.264 + AAC) con el estilo de El Gabinete Negro.

Uso: python reels.py <nombre>   (o sin argumentos para generarlos todos)
Cada reel es una lista de escenas; cada escena dibuja un fotograma en función de t (0-1).
La música es un drone ambiental generado con ffmpeg (ruido marrón filtrado y una nota grave): sin derechos de terceros.
Zona segura de Instagram: el texto importante va entre y=280 y y=1500.
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

import estilo
from estilo import (CREMA, DORADO, DORADO_CLARO, MARCA, RAIZ, RECURSOS, fuente, parrafo, rombo,
                    texto_dorado)

VW, VH, FPS = 1080, 1920, 30
N = RECURSOS / "novedades"


# ------------------------------------------------------------ utilidades
def fondo_vertical(semilla=7, brillo=(0.5, 0.45), intensidad=0.55):
    """El lienzo de estilo.py, pero en 9:16."""
    w0, h0 = estilo.W, estilo.H
    estilo.W, estilo.H = VW, VH
    try:
        return estilo.lienzo(brillo_verde=brillo, intensidad=intensidad, semilla=semilla)
    finally:
        estilo.W, estilo.H = w0, h0


def marco_v(img, margen=40, alfa=1.0):
    d = ImageDraw.Draw(img)
    m1, m2 = margen, margen + 11
    d.rectangle([m1, m1, VW - m1, VH - m1], outline=DORADO + (int(230 * alfa),), width=2)
    d.rectangle([m2, m2, VW - m2, VH - m2], outline=DORADO + (int(120 * alfa),), width=1)


def suave(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


def aparicion(t, ent=0.18, sal=0.85):
    """Opacidad: entra en [0, ent], se mantiene y sale en [sal, 1]."""
    if t < ent:
        return suave(t / ent)
    if t > sal:
        return 1 - suave((t - sal) / (1 - sal))
    return 1.0


def capa_texto(dibujar):
    capa = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
    dibujar(capa)
    return capa


def con_alfa(capa, a):
    if a >= 1:
        return capa
    r, g, b, al = capa.split()
    al = al.point(lambda v: int(v * a))
    return Image.merge("RGBA", (r, g, b, al))


def portada_img(ruta, alto):
    p = Image.open(ruta).convert("RGBA")
    p = p.resize((int(p.width * alto / p.height), alto), Image.LANCZOS)
    ImageDraw.Draw(p).rectangle([0, 0, p.width - 1, p.height - 1], outline=DORADO + (200,), width=3)
    pad = 60
    cap = Image.new("RGBA", (p.width + 2 * pad, p.height + 2 * pad), (0, 0, 0, 0))
    cap.alpha_composite(Image.new("RGBA", p.size, (0, 0, 0, 210)), (pad + 8, pad + 18))
    cap = cap.filter(ImageFilter.GaussianBlur(18))
    cap.alpha_composite(p, (pad, pad))
    return cap


def pegar_centrado(img, capa, cx, cy, escala=1.0, alfa=1.0):
    if escala != 1.0:
        capa = capa.resize((int(capa.width * escala), int(capa.height * escala)), Image.BICUBIC)
    img.alpha_composite(con_alfa(capa, alfa), (int(cx - capa.width / 2), int(cy - capa.height / 2)))


def logo_v(img, y=1640, ancho=300, alfa=1.0):
    logo = Image.open(MARCA / "logo.png").convert("RGBA")
    logo = logo.resize((ancho, int(logo.height * ancho / logo.width)), Image.LANCZOS)
    img.alpha_composite(con_alfa(logo, alfa), ((VW - ancho) // 2, int(y - logo.height / 2)))


def render(nombre, escenas, salida, semilla=7):
    """escenas: lista de (duración_s, función(img, t))."""
    salida.parent.mkdir(parents=True, exist_ok=True)
    total = sum(d for d, _ in escenas)
    silencioso = salida.with_suffix(".mudo.mp4")
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}",
        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(silencioso)], stdin=subprocess.PIPE)
    base = fondo_vertical(semilla)
    for dur, f in escenas:
        n = int(round(dur * FPS))
        for i in range(n):
            img = base.copy()
            f(img, i / max(n - 1, 1))
            ff.stdin.write(img.convert("RGB").tobytes())
    ff.stdin.close()
    ff.wait()
    # drone ambiental generado: ruido marrón filtrado + nota grave, con fundidos
    audio = (f"anoisesrc=color=brown:amplitude=0.5:duration={total}:sample_rate=44100,lowpass=f=420,"
             f"volume=0.55[n];sine=frequency=55:duration={total}:sample_rate=44100,volume=0.18[s];"
             f"sine=frequency=82.4:duration={total}:sample_rate=44100,volume=0.08[q];"
             f"[n][s][q]amix=inputs=3:normalize=0,afade=t=in:d=1.5,afade=t=out:st={total - 2}:d=2,"
             f"aecho=0.8:0.6:600:0.3,alimiter=limit=0.8[a]")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", str(silencioso), "-filter_complex", audio,
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(salida)], check=True)
    silencioso.unlink()
    # portada del reel (fotograma de referencia) para revisar
    print("guardado", salida.relative_to(RAIZ), f"{total:.1f} s")


def texto_central(lineas, y0, tam=86, paso=110, cursiva=None):
    def dib(c):
        y = y0
        for l in lineas:
            texto_dorado(c, (VW / 2, y), l, fuente("titulo", tam))
            y += paso
        if cursiva:
            parrafo(c, VW / 2, y + 10, cursiva, fuente("cursiva", 50), color=DORADO_CLARO, ancho_max=900)
    return capa_texto(dib)


# ------------------------------------------------------------ reel 1: El peligro azul
def reel_peligro_azul():
    t1 = texto_central(["Tres rastros suben", "por la nieve"], 820)
    t2 = texto_central(["Ninguno baja"], 360, tam=96)
    t3 = texto_central(["Arriba no hay nadie"], 360, tam=88)

    cro = Image.open(N / "el-peligro-azul_croquis_1911.png").convert("L")
    cro = ImageOps.autocontrast(cro, cutoff=1)
    lw = 900
    cro = cro.resize((lw, int(cro.height * lw / cro.width)), Image.LANCZOS)
    a = np.asarray(cro).astype(np.float32) / 255
    tinta, papel = np.array((52, 36, 20), np.float32), np.array((226, 211, 178), np.float32)
    lam = Image.fromarray((tinta + (papel - tinta) * a[..., None]).astype(np.uint8)).convert("RGBA")
    ImageDraw.Draw(lam).rectangle([0, 0, lam.width - 1, lam.height - 1], outline=DORADO + (230,), width=3)
    pie = capa_texto(lambda c: parrafo(c, VW / 2, 1500, "Croquis de la edición de 1911", fuente("cursiva", 44),
                                       color=DORADO_CLARO))

    port = portada_img(N / "el-peligro-azul_portada.jpg", 900)

    def cierre_txt(c):
        texto_dorado(c, (VW / 2, 330), "El peligro azul", fuente("titulo", 104))
        parrafo(c, VW / 2, 1360, "Hay terrores que vienen de abajo.\nEste viene de encima.", fuente("texto_bold", 50),
                ancho_max=950)
        parrafo(c, VW / 2, 1500, "Maurice Renard  ·  Límite Abisal XX", fuente("cursiva", 42), color=DORADO_CLARO)
    cierre = capa_texto(cierre_txt)

    def e1(img, t):
        marco_v(img, alfa=t)
        img.alpha_composite(con_alfa(t1, aparicion(t, 0.3, 0.8)))

    def e2(img, t):
        marco_v(img)
        esc = 1.0 + 0.05 * t
        pegar_centrado(img, lam, VW / 2, 960 - 40 * t, escala=esc, alfa=min(1, t * 4))
        img.alpha_composite(con_alfa(t2, aparicion(t, 0.25, 0.85)))
        img.alpha_composite(con_alfa(pie, aparicion(t, 0.3, 1.01)))

    def e3(img, t):
        marco_v(img)
        pegar_centrado(img, lam, VW / 2, 920, escala=1.05 + 0.08 * t, alfa=1 - suave((t - 0.75) / 0.25) if t > 0.75 else 1)
        img.alpha_composite(con_alfa(t3, aparicion(t, 0.2, 0.8)))

    def e4(img, t):
        marco_v(img)
        pegar_centrado(img, port, VW / 2, 860, escala=0.92 + 0.06 * t, alfa=suave(t / 0.2))
        img.alpha_composite(con_alfa(cierre, suave((t - 0.1) / 0.2)))
        logo_v(img, alfa=suave((t - 0.3) / 0.2))

    return [(3.2, e1), (4.2, e2), (3.0, e3), (5.6, e4)]


# ------------------------------------------------------------ reel 2: Archivo Arcano, para regalar
def reel_arcano():
    t1 = texto_central(["Cuatro piezas", "para quien lee", "de noche"], 760, tam=92)
    tapas = [("casas.png", "El libro de las\ncasas encantadas"), ("cultos.jpg", "El libro de los\ncultos prohibidos"),
             ("objetos.jpg", "El libro de los\nobjetos malditos"), ("dracula.jpg", "Drácula.\nLos manuscritos perdidos")]
    caps = [portada_img(RECURSOS / f, 1000) for f, _ in tapas]
    rotulos = [capa_texto(lambda c, n=n: parrafo(c, VW / 2, 1440, n, fuente("texto_bold", 52), ancho_max=950))
               for _, n in tapas]
    cab = capa_texto(lambda c: estilo.rotulo(c, (VW / 2, 300), "Archivo Arcano  ·  Tapa dura", 34))

    def cierre_txt(c):
        texto_dorado(c, (VW / 2, 330), "Un regalo que se guarda", fuente("titulo", 84))
        parrafo(c, VW / 2, 1360, "Tapa dura e ilustraciones.\nPara leer mucho después de las fiestas.", fuente("texto_bold", 50),
                ancho_max=950)
        parrafo(c, VW / 2, 1500, "Enlace en la bio", fuente("cursiva", 44), color=DORADO_CLARO)
    cierre = capa_texto(cierre_txt)
    mini = [portada_img(RECURSOS / f, 440) for f, _ in tapas]

    def e1(img, t):
        marco_v(img, alfa=t)
        img.alpha_composite(con_alfa(t1, aparicion(t, 0.3, 0.8)))

    def tapa(i):
        def e(img, t):
            marco_v(img)
            img.alpha_composite(cab)
            pegar_centrado(img, caps[i], VW / 2 + (1 - suave(t / 0.25)) * 160, 860, escala=0.9 + 0.06 * t,
                           alfa=aparicion(t, 0.2, 0.88))
            img.alpha_composite(con_alfa(rotulos[i], aparicion(t, 0.3, 0.85)))
        return e

    def e_fin(img, t):
        marco_v(img)
        pos = [(VW / 2 - 200, 650), (VW / 2 + 200, 650), (VW / 2 - 200, 1080), (VW / 2 + 200, 1080)]
        for k, (m, p) in enumerate(zip(mini, pos)):
            pegar_centrado(img, m, *p, alfa=suave((t - k * 0.06) / 0.15))
        img.alpha_composite(con_alfa(cierre, suave((t - 0.25) / 0.15)))
        logo_v(img, alfa=suave((t - 0.35) / 0.15))

    return [(2.8, e1)] + [(2.4, tapa(i)) for i in range(4)] + [(5.0, e_fin)]


REELS = {
    "peligro_azul": (reel_peligro_azul, "publicaciones/2026-11-30_semana/2026-12-04_reel_peligro_azul.mp4", 81),
    "arcano": (reel_arcano, "publicaciones/2026-12-07_semana/2026-12-07_reel_arcano.mp4", 82),
}

if __name__ == "__main__":
    for nombre in (sys.argv[1:] or REELS):
        f, ruta, sem = REELS[nombre]
        render(nombre, f(), RAIZ / ruta, semilla=sem)
