"""Reels v2 (8-12-2026): más producción con las mismas herramientas gratuitas.

Qué cambia frente a reels.py:
- Gancho en el primer fotograma: imagen y texto ya visibles en t=0 (nada de fundido desde negro).
- Fondo vivo: ilustraciones del libro a sangre con movimiento de cámara continuo (Ken Burns) y parallax.
- Atmósfera: grano de película animado, parpadeo de vela, polvo en suspensión y halo de luz.
- Transiciones encadenadas (fundido cruzado): ningún fotograma vacío entre escenas.
- Texto que entra por líneas (sube y aparece) con velo oscuro para leerse sobre cualquier imagen.
- Sonido: drone + viento + golpes graves sincronizados con los cortes (todo sintetizado, sin derechos).
- Codificación: H.264 High, CRF 18 con tope de 10 Mbps (Instagram recomprime: más no aporta), preset slow; AAC 192 kbps a 48 kHz. Portada (fotograma) exportada en JPG.
Uso: python3.13 reels_v2.py licantropos
"""
import math
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

import estilo
from estilo import (libro_3d, sello_lacre, CREMA, DORADO, DORADO_CLARO, MARCA, NEGRO, RAIZ, RECURSOS, VERDE, duotono, fuente,
                    texto_dorado)

VW, VH, FPS = 1080, 1920, 30
N = RECURSOS / "novedades"
RNG = np.random.default_rng(5)


# ------------------------------------------------------------ curvas
def suave(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def sale(t):  # ease-out
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


# ------------------------------------------------------------ material
def preparar_arte(ruta, ancho, alto, caja=None, oscuridad=0.45, color=False, desenfoque=0):
    """Ilustración en duotono (o color apagado), ya oscurecida, a un tamaño mayor que el cuadro para moverla."""
    im = Image.open(ruta)
    if caja:
        im = im.crop(caja)
    im = ImageOps.fit(im.convert("RGB"), (ancho, alto), Image.LANCZOS)
    if desenfoque:
        im = im.filter(ImageFilter.GaussianBlur(desenfoque))
    if color:
        a = np.asarray(ImageOps.autocontrast(im, cutoff=1)).astype(np.float32)
        g = a.mean(axis=2, keepdims=True)
        a = (g + (a - g) * 0.55) * np.array([1.0, 0.95, 0.86])
    else:
        a = np.asarray(duotono(ImageOps.autocontrast(im.convert("L"), cutoff=1)))[..., :3].astype(np.float32)
    return a * (1 - oscuridad)


def encuadre(arte, t, z0=1.0, z1=1.12, c0=(0.5, 0.5), c1=(0.5, 0.5)):
    """Ken Burns: recorta del arte un cuadro VW×VH con zoom y centro interpolados (t 0-1)."""
    h, w = arte.shape[:2]
    z = z0 + (z1 - z0) * t
    cw, ch = VW / z * (w / VW if w / VW < h / VH else h / VH), VH / z * (w / VW if w / VW < h / VH else h / VH)
    cx = (c0[0] + (c1[0] - c0[0]) * t) * w
    cy = (c0[1] + (c1[1] - c0[1]) * t) * h
    x0 = min(max(cx - cw / 2, 0), w - cw)
    y0 = min(max(cy - ch / 2, 0), h - ch)
    im = Image.fromarray(arte.astype(np.uint8)).resize((VW, VH), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    return np.asarray(im).astype(np.float32)


_yy, _xx = np.mgrid[0:VH, 0:VW].astype(np.float32)
VINETA = (1 - np.clip(np.sqrt(((_xx - VW / 2) / VW) ** 2 + ((_yy - VH / 2) / VH) ** 2) - 0.26, 0, 1) * 1.25)[..., None]
DEGRADADO = (1 - np.clip(1 - _yy / (VH * 0.30), 0, 1) ** 1.5 * 0.75) * (1 - np.clip((_yy - VH * 0.66) / (VH * 0.34), 0, 1) ** 1.3 * 0.8)
DEGRADADO = DEGRADADO[..., None]
GRANOS = [RNG.normal(0, 3.5, (VH // 2, VW // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1) for _ in range(6)]


class Polvo:
    """Motas de polvo que flotan hacia arriba, con desenfoque por profundidad."""
    def __init__(self, n=70, semilla=9):
        r = np.random.default_rng(semilla)
        self.x, self.y = r.uniform(0, VW, n), r.uniform(0, VH, n)
        self.v, self.rad = r.uniform(8, 38, n), r.uniform(1.0, 3.6, n)
        self.a, self.f = r.uniform(30, 120, n), r.uniform(0, 6.28, n)

    def dibujar(self, img, seg):
        capa = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        for x, y, v, r, a, f in zip(self.x, self.y, self.v, self.rad, self.a, self.f):
            yy = (y - v * seg) % VH
            xx = x + 14 * math.sin(seg * 0.7 + f)
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(236, 214, 160, int(a)))
        img.alpha_composite(capa.filter(ImageFilter.GaussianBlur(1.2)))


def acabar(base, seg, i):
    """Viñeta, degradados para el texto, parpadeo de vela y grano animado."""
    vela = 0.94 + 0.04 * math.sin(seg * 7.3) + 0.025 * math.sin(seg * 13.1 + 1.3)
    a = base * VINETA * DEGRADADO * vela
    a += np.array(VERDE, np.float32) * 0.25 * (1 - np.clip(a.mean(axis=2, keepdims=True) / 50, 0, 1))
    a += GRANOS[i % len(GRANOS)]
    return a


# ------------------------------------------------------------ texto
def capa_lineas(lineas, y0):
    """lineas: lista de (texto, fuente, color|'oro', alto_de_línea). Devuelve una capa por línea."""
    capas, y = [], y0
    for texto, f, color, paso in lineas:
        c = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
        velo = Image.new("L", (VW, VH), 0)
        ImageDraw.Draw(velo).text((VW / 2, y), texto, font=f, fill=255, anchor="mm")
        velo = velo.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(26))
        sombra = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
        sombra.putalpha(velo.point(lambda v: int(v * 0.8)))
        c.alpha_composite(sombra)
        if color == "oro":
            texto_dorado(c, (VW / 2, y), texto, f)
        else:
            ImageDraw.Draw(c).text((VW / 2, y), texto, font=f, fill=color, anchor="mm")
        capas.append(c)
        y += paso
    return capas


def revelar(img, capas, t_local, retardo=0.22, dur=0.5, salida=None):
    """Cada línea sube 28 px y aparece, escalonada. salida = segundo local en que empiezan a irse."""
    for k, c in enumerate(capas):
        p = sale((t_local - k * retardo) / dur)
        if salida is not None and t_local > salida:
            p *= 1 - suave((t_local - salida) / 0.35)
        if p <= 0:
            continue
        cc = c if p >= 1 else c.copy()
        if p < 1:
            al = cc.getchannel("A").point(lambda v: int(v * p))
            cc.putalpha(al)
        img.alpha_composite(cc, (0, int(28 * (1 - p))))


def marco_v(img, alfa=1.0):
    d = ImageDraw.Draw(img)
    m1, m2 = 40, 51
    d.rectangle([m1, m1, VW - m1, VH - m1], outline=DORADO + (int(220 * alfa),), width=2)
    d.rectangle([m2, m2, VW - m2, VH - m2], outline=DORADO + (int(110 * alfa),), width=1)


def logo_v(img, y=1700, ancho=260, alfa=1.0):
    logo = Image.open(MARCA / "logo.png").convert("RGBA")
    logo = logo.resize((ancho, int(logo.height * ancho / logo.width)), Image.LANCZOS)
    if alfa < 1:
        logo.putalpha(logo.getchannel("A").point(lambda v: int(v * alfa)))
    img.alpha_composite(logo, ((VW - ancho) // 2, int(y - logo.height / 2)))


def libro(ruta, alto):
    """La portada con volumen de estilo.py, en su propia capa transparente."""
    lienzo = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
    estilo.portada_volumen(lienzo, ruta, (VW / 2, VH / 2), alto)
    return lienzo.crop(lienzo.getbbox())


# ------------------------------------------------------------ sonido
def sonido(ruta, total, cortes, sr=48000, sellos=()):
    n = int(total * sr)
    t = np.arange(n) / sr
    r = np.random.default_rng(1)
    # drone: ruido marrón + quinta grave con trémolo lento
    marron = np.cumsum(r.normal(0, 1, n)); marron -= np.convolve(marron, np.ones(2000) / 2000, "same")
    marron /= np.abs(marron).max() + 1e-9
    drone = 0.22 * marron + 0.16 * np.sin(2 * np.pi * 55 * t) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.13 * t))
    drone += 0.07 * np.sin(2 * np.pi * 82.4 * t + 0.6) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.21 * t))
    # viento: ruido filtrado (media móvil) con ráfagas lentas
    viento = np.convolve(r.normal(0, 1, n), np.ones(24) / 24, "same")
    viento *= 0.10 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.09 * t + 1) ** 2)
    pista = drone + viento
    for c in cortes:  # golpe grave + soplo de entrada
        i = int(c * sr)
        k = np.arange(n - i) / sr
        golpe = np.sin(2 * np.pi * (38 + 30 * np.exp(-k * 9)) * k) * np.exp(-k * 2.6) * 0.55
        pista[i:] += golpe
        j0 = max(0, i - int(0.45 * sr))
        if i - j0 < 100:
            continue
        sop = np.convolve(r.normal(0, 1, i - j0), np.ones(8) / 8, "same") * np.linspace(0, 1, i - j0) ** 2 * 0.18
        pista[j0:i] += sop
    for c in sellos:  # el sello de lacre: golpe seco y corto, con chasquido
        i = int(c * sr)
        k = np.arange(min(n - i, int(0.6 * sr))) / sr
        seco = np.sin(2 * np.pi * (70 + 60 * np.exp(-k * 30)) * k) * np.exp(-k * 9) * 0.7
        seco += r.normal(0, 1, len(k)) * np.exp(-k * 60) * 0.25
        pista[i:i + len(k)] += seco
    fade = np.minimum(1, np.minimum(t / 0.05, (total - t) / 1.6))
    pista = np.tanh(pista * fade * 1.2) * 0.85
    est = np.stack([pista, np.roll(pista, 240)], axis=1)  # pequeño ensanche estéreo
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((est * 32767).astype(np.int16).tobytes())


# ------------------------------------------------------------ render
def render(escenas, salida, fundido=0.45, portada_seg=None, sellos=()):
    """escenas: lista de (duración, función(img, t_local_segundos, seg_global) -> img RGBA 'base' ya pintada).
    Las escenas se encadenan con un fundido cruzado de `fundido` segundos."""
    salida.parent.mkdir(parents=True, exist_ok=True)
    inicios, acc = [], 0.0
    for d, _ in escenas:
        inicios.append(acc); acc += d - fundido
    total = acc + fundido
    mudo, wav = salida.with_suffix(".mudo.mp4"), salida.with_suffix(".wav")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-profile:v", "high",
                           "-preset", "slow", "-crf", "18", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           str(mudo)], stdin=subprocess.PIPE)
    polvo = Polvo()
    nfr = int(round(total * FPS))
    for i in range(nfr):
        seg = i / FPS
        activos = [(k, seg - inicios[k]) for k, (d, _) in enumerate(escenas) if 0 <= seg - inicios[k] < d]
        frames = []
        for k, tl in activos:
            frames.append((escenas[k][1](tl, seg), k, tl))
        if len(frames) == 1:
            img = frames[0][0]
        else:
            (a, _, _), (b, _, tlb) = frames[0], frames[-1]
            img = Image.blend(a, b, suave(tlb / fundido))
        polvo.dibujar(img, seg)
        ff.stdin.write(img.convert("RGB").tobytes())
        if portada_seg is not None and abs(seg - portada_seg) < 0.5 / FPS:
            img.convert("RGB").save(salida.with_suffix(".portada.jpg"), quality=94, subsampling=0)
    ff.stdin.close(); ff.wait()
    # sellos: (índice de escena, segundo local) -> segundo global
    sonido(wav, total, [0.0] + [inicios[k] + fundido * 0.5 for k in range(1, len(escenas))],
           sellos=[inicios[k] + s for k, s in sellos])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mudo), "-i", str(wav), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", str(salida)], check=True)
    mudo.unlink(); wav.unlink()
    print("guardado", salida.relative_to(RAIZ), f"{total:.1f} s")


def base_rgba(a):
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


# ------------------------------------------------------------ reel: El libro de los licántropos
def reel_licantropos():
    # material
    gev = Image.open(N / "el-libro-de-los-licantropos_lamina_gevaudan.jpg").convert("L")
    banda_alto = 1060
    gev = ImageOps.autocontrast(gev.resize((int(gev.width * banda_alto / gev.height), banda_alto), Image.LANCZOS), cutoff=1)
    gev_rgb = np.asarray(duotono(gev))[..., :3].astype(np.float32)
    gev_fondo = preparar_arte(N / "el-libro-de-los-licantropos_lamina_gevaudan.jpg", 1500, 2400, oscuridad=0.72, desenfoque=14)
    cran = preparar_arte(N / "el-libro-de-los-licantropos_lamina_cranach.jpg", 1400, 2400, caja=(80, 60, 1840, 2290),
                         oscuridad=0.42)
    cran_fondo = preparar_arte(N / "el-libro-de-los-licantropos_lamina_cranach.jpg", 1300, 2300, caja=(80, 60, 1840, 2290),
                               oscuridad=0.7, desenfoque=16)
    tapa = libro(N / "el-libro-de-los-licantropos_portada.jpg", 940)

    T = fuente("titulo", 104); T2 = fuente("titulo", 78); C = fuente("cursiva", 56); B = fuente("texto_bold", 60)
    l1 = capa_lineas([("Hay algo en el bosque", T, "oro", 120), ("que no termina", T2, "oro", 96),
                      ("de ser un animal", T2, "oro", 96)], 330)
    l2 = capa_lineas([("Antes de la luna llena", T2, "oro", 100), ("y de la bala de plata,", T2, "oro", 120),
                      ("el hombre lobo era el vecino.", C, DORADO_CLARO, 80)], 1420)
    l3 = capa_lineas([("Trece textos.", T, "oro", 124), ("De Petronio a Saki.", T2, "oro", 110),
                      ("Leyendas, actas de procesos reales", B, CREMA, 74), ("y cuentos góticos.", B, CREMA, 74)], 1300)
    l4 = capa_lineas([("El libro de los licántropos", fuente("titulo", 80), "oro", 0)], 250)
    l5 = capa_lineas([("Archivo Arcano V  ·  Tapa dura", fuente("rotulo", 36), DORADO_CLARO, 70),
                      ("Ya disponible. Enlace en la bio.", C, CREMA, 0)], 1540)

    def e1(tl, seg):  # gancho: el lobo de Gévaudan, banda grabada que se desliza
        a = acabar(encuadre(gev_fondo, tl / 4.2, 1.0, 1.06), seg, int(seg * FPS))
        img = base_rgba(a)
        bw = gev_rgb.shape[1]
        x0 = int((bw - VW) * (0.62 - 0.10 * tl / 4.2))  # el lobo, en el centro
        banda = base_rgba(gev_rgb[:, x0:x0 + VW] * 0.92)
        mask = Image.new("L", banda.size, 255)
        md = ImageDraw.Draw(mask)
        for k in range(90):  # bordes de la banda fundidos
            v = int(255 * k / 90)
            md.line([(0, k), (VW, k)], fill=v); md.line([(0, banda.height - 1 - k), (VW, banda.height - 1 - k)], fill=v)
        banda.putalpha(mask)
        img.alpha_composite(banda, (0, 800 - int(30 * tl / 4.2)))
        marco_v(img)
        revelar(img, l1, tl + 0.6, retardo=0.35)  # +0.6: la primera línea ya está en el fotograma 0
        return img

    def e2(tl, seg):  # Cranach, la cámara baja por el grabado
        img = base_rgba(acabar(encuadre(cran, tl / 4.6, 1.05, 1.2, (0.42, 0.25), (0.55, 0.62)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l2, tl - 0.3)
        return img

    def e3(tl, seg):
        img = base_rgba(acabar(encuadre(cran, tl / 4.0, 1.25, 1.4, (0.5, 0.7), (0.6, 0.58)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l3, tl - 0.25, retardo=0.25)
        return img

    def e4(tl, seg):  # cierre: el libro sube sobre su propia lámina desenfocada
        img = base_rgba(acabar(encuadre(cran_fondo, tl / 6.0, 1.0, 1.08), seg, int(seg * FPS)))
        estilo.halo(img, (VW / 2, 900), 700, fuerza=0.16 + 0.03 * math.sin(seg * 6.1))
        p = sale(tl / 1.1)
        esc = 0.9 + 0.08 * p + 0.025 * tl / 6.0
        t2 = tapa.resize((int(tapa.width * esc), int(tapa.height * esc)), Image.BICUBIC)
        if p < 1:
            t2.putalpha(t2.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(t2, (int(VW / 2 - t2.width / 2), int(900 - t2.height / 2 + 60 * (1 - p))))
        marco_v(img)
        revelar(img, l4, tl - 0.5)
        revelar(img, l5, tl - 1.0, retardo=0.3)
        logo_v(img, alfa=suave((tl - 1.6) / 0.5))
        return img

    return [(4.2, e1), (4.6, e2), (4.0, e3), (6.0, e4)]


def estampar(img, sello, cx, cy, tl):
    """El sello cae (escala 1.7 -> 1) en 0,18 s y se asienta. tl: segundos desde el golpe (puede ser < 0)."""
    if tl < -0.18:
        return
    p = sale((tl + 0.18) / 0.18)
    esc = 1.7 - 0.7 * p
    s = sello.resize((int(sello.width * esc), int(sello.height * esc)), Image.BICUBIC)
    if p < 1:
        s.putalpha(s.getchannel("A").point(lambda v: int(v * p)))
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def cierre_gabinete(fondo, frente, lomo, titulo, linea1, linea2, alto_libro=950, y_libro=915, dur=6.0, t_sello=2.3):
    """Cierre común de todos los reels: el libro en 3D gira hasta quedar de frente (enseña el lomo de paso),
    cae el sello de lacre y aparecen título, colección y llamada. Devuelve la función de escena.
    La cuadrícula del perfil recorta la portada del reel a 3:4 y solo enseña de y=240 a y=1680: título, libro y
    llamada van enteros dentro de esa franja, y el logotipo, fuera (29-12-2026)."""
    sello = sello_lacre(190)
    l_t = capa_lineas([(titulo, fuente("titulo", 84 if len(titulo) < 24 else 70), "oro", 0)], 335)
    l_b = capa_lineas([(linea1, fuente("rotulo", 34), DORADO_CLARO, 70), (linea2, fuente("cursiva", 56), CREMA, 0)], 1530)

    def e(tl, seg):
        img = base_rgba(acabar(encuadre(fondo, tl / dur, 1.0, 1.08), seg, int(seg * FPS)))
        estilo.halo(img, (VW / 2, y_libro), 720, fuerza=0.15 + 0.03 * math.sin(seg * 6.1))
        g = sale(tl / 3.0)
        ang = -50 + 44 * g + 2.0 * math.sin(tl * 1.3) * g   # de -38º (lomo) a -6º, con un leve balanceo
        lib = libro_3d(frente, lomo, ang, alto=alto_libro)
        a = suave(tl / 0.4)
        if a < 1:
            lib.putalpha(lib.getchannel("A").point(lambda v: int(v * a)))
        img.alpha_composite(lib, (int(VW / 2 - lib.width / 2), int(y_libro - lib.height / 2 + 50 * (1 - g))))
        marco_v(img)
        revelar(img, l_t, tl - 0.6)
        estampar(img, sello, VW / 2 + alto_libro * 0.30, y_libro + alto_libro * 0.42, tl - t_sello)
        revelar(img, l_b, tl - 1.3, retardo=0.3)
        logo_v(img, y=1765, ancho=240, alfa=suave((tl - 2.8) / 0.5))
        return img
    return e


def clip_en_mano(ruta, baja=150):
    """Vídeo del libro en la mano (recursos/en-mano/), un fotograma del clip por fotograma del reel.
    Se baja `baja` px, prolongando la cortina del fondo, para que el gancho quepa encima del libro."""
    crudo = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(ruta), "-vf", f"scale={VW}:{VH}", "-f", "rawvideo",
                            "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout
    clip = np.frombuffer(crudo, np.uint8).reshape(-1, VH, VW, 3)

    def cuadro(tl):
        f = clip[min(int(round(tl * FPS)), len(clip) - 1)]
        return np.concatenate([np.repeat(f[:1], baja, axis=0), f[:VH - baja]]).astype(np.float32)
    return cuadro


# ------------------------------------------------------------ reel: Lo que yace eternamente · formato «La primera línea»
def reel_lovecraft():
    R3 = RECURSOS / "3d"
    martin = preparar_arte(R3 / "martin_satan_despierta_1825.jpg", 1300, 2300, caja=(200, 230, 1770, 2280), oscuridad=0.12)
    lev = preparar_arte(R3 / "dore_destruccion_leviatan_1865.png", 1300, 2300, oscuridad=0.32)
    lev_fondo = preparar_arte(R3 / "dore_destruccion_leviatan_1865.png", 1300, 2300, oscuridad=0.72, desenfoque=16)
    R = fuente("rotulo", 34); Q = fuente("titulo", 74); C = fuente("cursiva", 54)
    cab = capa_lineas([("La primera línea", R, DORADO_CLARO, 0)], 230)
    l1 = capa_lineas([("«No hay en el mundo", Q, "oro", 98), ("fortuna mayor, creo,", Q, "oro", 98),
                      ("que la incapacidad", Q, "oro", 98), ("de la mente humana", Q, "oro", 98),
                      ("para relacionar entre sí", Q, "oro", 98), ("todo lo que hay en ella.»", Q, "oro", 0)], 600)
    l2 = capa_lineas([("Vivimos en una isla", Q, "oro", 98), ("de plácida ignorancia,", Q, "oro", 120),
                      ("rodeados por los negros", C, CREMA, 72), ("mares de lo infinito.", C, CREMA, 0)], 1180)
    l3 = capa_lineas([("H. P. Lovecraft", fuente("titulo", 92), "oro", 110),
                      ("«La llamada de Cthulhu»", C, CREMA, 0)], 880)

    def e1(tl, seg):  # gancho: la frase ya está empezando en el fotograma 0
        img = base_rgba(acabar(encuadre(martin, tl / 5.4, 1.0, 1.12, (0.5, 0.35), (0.5, 0.55)), seg, int(seg * FPS)))
        marco_v(img)
        img.alpha_composite(cab[0])
        revelar(img, l1, tl + 0.5, retardo=0.42, dur=0.55)
        return img

    def e2(tl, seg):
        img = base_rgba(acabar(encuadre(lev, tl / 4.4, 1.2, 1.35, (0.5, 0.22), (0.6, 0.62)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l2, tl - 0.2, retardo=0.35)
        return img

    def e3(tl, seg):
        img = base_rgba(acabar(encuadre(lev_fondo, tl / 2.6, 1.0, 1.05), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l3, tl - 0.2, retardo=0.4)
        return img

    e4 = cierre_gabinete(lev_fondo, R3 / "lo-que-yace-eternamente_frente.jpg", R3 / "lo-que-yace-eternamente_lomo.jpg",
                         "Lo que yace eternamente", "Límite Abisal  ·  Tapa dura ilustrada",
                         "Nueve textos. Enlace en la bio.")
    return [(5.4, e1), (4.4, e2), (2.6, e3), (6.4, e4)], [(3, 2.3)]


# ------------------------------------------------------------ reel: El hombre de arena · serie «Si te gustó…» (14-12-2026)
def reel_hoffmann():
    tapa = RECURSOS / "hoffmann.jpg"
    caja = (231, 965, 1188, 1600)  # solo la ilustración de la portada (sin título, subtítulo ni autor)
    arte = preparar_arte(tapa, 1300, 2300, caja=caja, oscuridad=0.28)
    arte_ojos = preparar_arte(tapa, 1300, 2300, caja=(330, 965, 1080, 1320), oscuridad=0.3)
    fondo = preparar_arte(tapa, 1300, 2300, caja=caja, oscuridad=0.72, desenfoque=16)
    R = fuente("rotulo", 34); T = fuente("titulo", 92); T2 = fuente("titulo", 76); C = fuente("cursiva", 56)
    cab = capa_lineas([("Si te gustó El cascanueces…", R, DORADO_CLARO, 0)], 230)
    l1 = capa_lineas([("Cada diciembre", T, "oro", 110), ("vuelve El cascanueces.", T2, "oro", 120),
                      ("Su autor guardaba", C, CREMA, 72), ("otra historia.", C, CREMA, 0)], 1250)
    l2 = capa_lineas([("1816. E. T. A. Hoffmann", T2, "oro", 98), ("publica un cuento de Navidad.", C, CREMA, 120),
                      ("Ese mismo año,", T2, "oro", 98), ("El hombre de arena:", T2, "oro", 98),
                      ("ojos, autómatas, locura.", C, CREMA, 0)], 1180)
    l3 = capa_lineas([("En 1919, Freud", T, "oro", 112), ("lo eligió para explicar", T2, "oro", 98),
                      ("lo siniestro.", T2, "oro", 0)], 820)

    def e1(tl, seg):  # gancho: los ojos de la portada, la frase ya en pantalla
        img = base_rgba(acabar(encuadre(arte_ojos, tl / 5.0, 1.0, 1.1, (0.5, 0.45), (0.5, 0.5)), seg, int(seg * FPS)))
        marco_v(img)
        img.alpha_composite(cab[0])
        revelar(img, l1, tl + 0.6, retardo=0.4)
        return img

    def e2(tl, seg):  # la muñeca y la figura: la cámara recorre la ilustración
        img = base_rgba(acabar(encuadre(arte, tl / 5.2, 1.05, 1.2, (0.25, 0.55), (0.6, 0.45)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l2, tl - 0.2, retardo=0.38)
        return img

    def e3(tl, seg):
        img = base_rgba(acabar(encuadre(fondo, tl / 3.4, 1.0, 1.06), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l3, tl - 0.2, retardo=0.38)
        return img

    e4 = cierre_gabinete(fondo, tapa, None, "El hombre de arena", "Cámara Sellada  ·  Vol. VII",
                         "Cinco relatos. Enlace en la bio.")
    return [(5.0, e1), (5.2, e2), (3.4, e3), (6.4, e4)], [(3, 2.3)]


# ------------------------------------------------------------ reel: Makt myrkranna · serie «Tres ingredientes» (17-12-2026)
def reel_makt():
    R3 = RECURSOS / "3d"
    tapa = N / "makt-myrkranna_portada.jpg"
    caja = (300, 770, 1300, 2280)  # solo la ilustración de la portada
    arte = preparar_arte(tapa, 1300, 2300, caja=caja, oscuridad=0.3)
    arte_casa = preparar_arte(tapa, 1300, 2300, caja=(450, 1500, 1150, 2280), oscuridad=0.3)
    fondo = preparar_arte(tapa, 1300, 2300, caja=caja, oscuridad=0.72, desenfoque=16)
    R = fuente("rotulo", 34); T = fuente("titulo", 104); T2 = fuente("titulo", 76); C = fuente("cursiva", 56)
    cab = capa_lineas([("Tres ingredientes", R, DORADO_CLARO, 0)], 230)
    l1 = capa_lineas([("Creías conocer", T, "oro", 124), ("Drácula.", T, "oro", 130),
                      ("En Islandia lo leyeron", C, CREMA, 72), ("de otra manera.", C, CREMA, 0)], 1180)
    l2 = capa_lineas([("Reikiavik, 1900.", T2, "oro", 110), ("Un periódico publica", C, CREMA, 72),
                      ("Drácula por entregas,", C, CREMA, 72), ("con un prólogo", C, CREMA, 72),
                      ("firmado por Stoker.", C, CREMA, 0)], 1150)
    l3 = capa_lineas([("I. Un pasante", T2, "oro", 90), ("llamado Thomas Harker.", C, CREMA, 130),
                      ("II. Una mujer que ronda", T2, "oro", 90), ("al prisionero.", C, CREMA, 130),
                      ("III. Un conde que quiere", T2, "oro", 90), ("mucho más que Londres.", C, CREMA, 0)], 640)

    def e1(tl, seg):  # gancho: la figura en la niebla, la frase ya en pantalla
        img = base_rgba(acabar(encuadre(arte, tl / 4.6, 1.0, 1.1, (0.5, 0.3), (0.5, 0.4)), seg, int(seg * FPS)))
        marco_v(img)
        img.alpha_composite(cab[0])
        revelar(img, l1, tl + 0.6, retardo=0.4)
        return img

    def e2(tl, seg):  # la casa en la costa
        img = base_rgba(acabar(encuadre(arte_casa, tl / 4.8, 1.05, 1.18, (0.5, 0.4), (0.5, 0.6)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l2, tl - 0.2, retardo=0.38)
        return img

    def e3(tl, seg):  # los tres ingredientes, uno a uno
        img = base_rgba(acabar(encuadre(fondo, tl / 5.4, 1.0, 1.06), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l3, tl - 0.2, retardo=0.62)
        return img

    e4 = cierre_gabinete(fondo, R3 / "makt-myrkranna_frente.jpg", R3 / "makt-myrkranna_lomo.jpg",
                         "Makt myrkranna", "Límite Abisal  ·  Vol. XIX",
                         "El Drácula islandés. Enlace en la bio.")
    return [(4.6, e1), (4.8, e2), (5.4, e3), (6.4, e4)], [(3, 2.3)]


# ------------------------------------------------------------ reel: El Rey de Amarillo · serie «Si te gustó…» (28-12-2026)
def reel_amarillo():
    tapa = RECURSOS / "reyamarillo.jpg"
    caja = (300, 670, 1140, 1560)  # la ilustración, sin el libro en inglés del pie
    arte = preparar_arte(tapa, 1300, 2300, caja=(420, 690, 920, 1575), oscuridad=0.12, color=True)
    arte2 = preparar_arte(tapa, 1300, 2300, caja=(620, 700, 1140, 1560), oscuridad=0.3, color=True)
    fondo = preparar_arte(tapa, 1300, 2300, caja=caja, oscuridad=0.7, desenfoque=16, color=True)
    R = fuente("rotulo", 34); T = fuente("titulo", 100); T2 = fuente("titulo", 76); C = fuente("cursiva", 56)
    cab = capa_lineas([("Si te gustó True Detective…", R, DORADO_CLARO, 0)], 230)
    l1 = capa_lineas([("Carcosa no nació", T2, "oro", 100), ("en la televisión.", T2, "oro", 120),
                      ("Nació en el siglo XIX.", C, CREMA, 0)], 1330)
    l2 = capa_lineas([("Ambrose Bierce", T2, "oro", 92), ("inventó el nombre.", C, CREMA, 130),
                      ("Robert W. Chambers,", T2, "oro", 92), ("en 1895, lo encerró", C, CREMA, 72),
                      ("en un libro maldito.", C, CREMA, 0)], 1180)
    l3 = capa_lineas([("Una obra de teatro", T2, "oro", 100), ("que enloquece", T, "oro", 120),
                      ("a quien la lee.", T2, "oro", 0)], 820)

    def e1(tl, seg):  # gancho: la figura de amarillo, la frase ya en pantalla
        img = base_rgba(acabar(encuadre(arte, tl / 4.6, 1.0, 1.1, (0.5, 0.35), (0.5, 0.4)), seg, int(seg * FPS)))
        marco_v(img)
        img.alpha_composite(cab[0])
        revelar(img, l1, tl + 0.6, retardo=0.4)
        return img

    def e2(tl, seg):  # la ciudad en ruinas
        img = base_rgba(acabar(encuadre(arte2, tl / 5.2, 1.05, 1.18, (0.4, 0.4), (0.6, 0.55)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l2, tl - 0.2, retardo=0.38)
        return img

    def e3(tl, seg):
        img = base_rgba(acabar(encuadre(fondo, tl / 3.6, 1.0, 1.06), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l3, tl - 0.2, retardo=0.38)
        return img

    e4 = cierre_gabinete(fondo, tapa, None, "El Rey de Amarillo", "Límite Abisal  ·  Vol. VI",
                         "En la tienda, enlace en la bio.")
    return [(4.6, e1), (5.2, e2), (3.6, e3), (6.4, e4)], [(3, 2.3)]


# ------------------------------------------------------------ reel: cuatro tapas duras para Reyes · serie «¿Cuál abrirías?» (30-12-2026)
def reel_puertas():
    R3 = RECURSOS / "3d"
    casas, drac = RECURSOS / "casas.png", RECURSOS / "dracula.jpg"
    lic, mom = R3 / "el-libro-de-los-licantropos_frente.jpg", R3 / "el-libro-de-las-momias_frente.jpg"
    gancho = preparar_arte(casas, 1300, 2300, caja=(290, 520, 740, 1316), oscuridad=0.2)
    piezas = [  # (frente, lomo, número, título, línea, fondo)
        (casas, None, "I", "Una casa", "donde ya vive alguien.", preparar_arte(casas, 1200, 2130, caja=(150, 480, 880, 1450), oscuridad=0.66, desenfoque=12)),
        (drac, None, "II", "Un castillo", "y un final suprimido.", preparar_arte(drac, 1200, 2130, caja=(150, 900, 1260, 2000), oscuridad=0.66, desenfoque=12)),
        (lic, R3 / "el-libro-de-los-licantropos_lomo.jpg", "III", "Un bosque", "con luna llena.",
         preparar_arte(N / "el-libro-de-los-licantropos_lamina_cranach.jpg", 1200, 2130, caja=(80, 60, 1840, 2290), oscuridad=0.66, desenfoque=10)),
        (mom, R3 / "el-libro-de-las-momias_lomo.jpg", "IV", "Una tumba", "que estaba mejor cerrada.",
         preparar_arte(N / "el-libro-de-las-momias_lamina_roberts.jpg", 1200, 2130, oscuridad=0.66, desenfoque=10)),
    ]
    R = fuente("rotulo", 34); T = fuente("titulo", 104); T2 = fuente("titulo", 84); C = fuente("cursiva", 60)
    cab = capa_lineas([("¿Cuál abrirías?", R, DORADO_CLARO, 0)], 230)
    l1 = capa_lineas([("Cuatro puertas.", T, "oro", 130), ("Solo puedes", T2, "oro", 104), ("abrir una.", T2, "oro", 0)], 1300)
    sello = sello_lacre(170)

    def e1(tl, seg):
        img = base_rgba(acabar(encuadre(gancho, tl / 3.4, 1.0, 1.16, (0.5, 0.45), (0.5, 0.55)), seg, int(seg * FPS)))
        marco_v(img)
        img.alpha_composite(cab[0])
        revelar(img, l1, tl + 0.6, retardo=0.35)
        return img

    def pieza(fr, lo, num, tit, lin, fondo):
        capas = capa_lineas([(num, fuente("rotulo", 60), DORADO_CLARO, 0)], 260)
        txt = capa_lineas([(tit, T, "oro", 110), (lin, C, CREMA, 0)], 1500)

        def e(tl, seg):
            img = base_rgba(acabar(encuadre(fondo, tl / 3.0, 1.0, 1.08), seg, int(seg * FPS)))
            estilo.halo(img, (VW / 2, 860), 700, fuerza=0.16)
            g = sale(tl / 2.0)
            lib = libro_3d(fr, lo, -44 + 30 * g, alto=900, grosor_rel=None if lo else 0.12)
            img.alpha_composite(lib, (int(VW / 2 - lib.width / 2), int(860 - lib.height / 2 + 40 * (1 - g))))
            marco_v(img)
            revelar(img, capas, tl + 0.3)
            revelar(img, txt, tl - 0.1, retardo=0.3)
            return img
        return e

    l_t = capa_lineas([("¿Cuál abrirías?", T, "oro", 0)], 335)
    l_b = capa_lineas([("Archivo Arcano  ·  Tapa dura", R, DORADO_CLARO, 74), ("Responde con un número: I, II, III o IV.", fuente("cursiva", 54), CREMA, 0)], 1530)
    pos = [(300, 655), (780, 655), (300, 1175), (780, 1175)]

    def e6(tl, seg):  # cierre: las cuatro piezas juntas y el sello
        img = base_rgba(acabar(encuadre(piezas[0][5], tl / 5.4, 1.0, 1.06), seg, int(seg * FPS)))
        estilo.halo(img, (VW / 2, 880), 760, fuerza=0.16)
        for k, ((fr, lo, *_), (x, y)) in enumerate(zip(piezas, pos)):
            a = suave((tl + 0.25 - 0.12 * k) / 0.4)
            if a <= 0:
                continue
            lib = libro_3d(fr, lo, -24 + 3 * math.sin(tl * 1.2 + k), alto=455, grosor_rel=None if lo else 0.12)
            if a < 1:
                lib.putalpha(lib.getchannel("A").point(lambda v: int(v * a)))
            img.alpha_composite(lib, (int(x - lib.width / 2), int(y - lib.height / 2)))
        marco_v(img)
        revelar(img, l_t, tl + 0.2)
        estampar(img, sello, VW / 2, 915, tl - 1.6)
        revelar(img, l_b, tl - 0.7, retardo=0.3)
        logo_v(img, y=1755, ancho=230, alfa=suave((tl - 1.8) / 0.5))
        return img

    return [(3.4, e1)] + [(2.9, pieza(*p)) for p in piezas] + [(5.4, e6)], [(5, 1.6)]


# ------------------------------------------------------------ reel: El tapón de cristal · serie «Tres ingredientes» (7-1-2027)
def reel_tapon():
    tapa = N / "el-tapon-de-cristal_portada.jpg"
    mano = preparar_arte(tapa, 1300, 2300, caja=(690, 715, 1338, 1860), oscuridad=0.08, color=True)
    calle = preparar_arte(tapa, 1300, 2300, caja=(952, 715, 1600, 1860), oscuridad=0.3, color=True)
    fondo = preparar_arte(tapa, 1300, 2300, caja=(30, 715, 678, 1860), oscuridad=0.62, desenfoque=12, color=True)
    R = fuente("rotulo", 34); T = fuente("titulo", 100); T2 = fuente("titulo", 80); C = fuente("cursiva", 58)
    cab = capa_lineas([("Tres ingredientes", R, DORADO_CLARO, 0)], 230)
    l1 = capa_lineas([("Un tapón de cristal.", T2, "oro", 108), ("No vale nada.", C, CREMA, 84),
                      ("Ya ha costado una vida.", C, CREMA, 0)], 1330)
    l2 = capa_lineas([("I. Un tapón", T2, "oro", 90), ("que desaparece de noche.", C, CREMA, 140),
                      ("II. Una lista", T2, "oro", 90), ("con veintisiete nombres.", C, CREMA, 140),
                      ("III. Una cabeza", T2, "oro", 90), ("camino de la guillotina.", C, CREMA, 0)], 640)
    l3 = capa_lineas([("Por primera vez,", T2, "oro", 110), ("Arsène Lupin", T, "oro", 124),
                      ("va un paso por detrás.", C, CREMA, 0)], 820)

    def e1(tl, seg):  # gancho: la mano con el tapón, la frase ya en pantalla
        img = base_rgba(acabar(encuadre(mano, tl / 4.6, 1.0, 1.14, (0.5, 0.45), (0.5, 0.3)), seg, int(seg * FPS)))
        marco_v(img)
        img.alpha_composite(cab[0])
        revelar(img, l1, tl + 0.6, retardo=0.45)
        return img

    def e2(tl, seg):
        img = base_rgba(acabar(encuadre(calle, tl / 5.6, 1.05, 1.16, (0.6, 0.4), (0.4, 0.55)) * 0.6, seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l2, tl - 0.2, retardo=0.5)
        return img

    def e3(tl, seg):
        img = base_rgba(acabar(encuadre(fondo, tl / 3.4, 1.0, 1.06), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l3, tl - 0.1, retardo=0.38)
        return img

    e4 = cierre_gabinete(fondo, tapa, None, "El tapón de cristal", "Archivo Lupin  ·  Dossier V",
                         "Lee el principio en elgabinetenegro.com")
    return [(4.6, e1), (5.6, e2), (3.4, e3), (6.4, e4)], [(3, 2.3)]


# ------------------------------------------------------------ reel: La guerra de los mundos · serie «La primera línea» (1-1-2027)
def reel_guerra():
    R3 = RECURSOS / "3d"
    rayo = preparar_arte(N / "la-guerra-de-los-mundos_lamina_rayo.jpg", 1300, 2300, caja=(60, 60, 1880, 2500), oscuridad=0.25)
    marciano = preparar_arte(N / "la-guerra-de-los-mundos_lamina_marciano.jpg", 1300, 2300, oscuridad=0.35)
    uno = preparar_arte(N / "la-guerra-de-los-mundos_lamina_uno_a_uno.jpg", 1300, 2300, oscuridad=0.45)
    fondo = preparar_arte(N / "la-guerra-de-los-mundos_lamina_rayo.jpg", 1300, 2300, caja=(60, 60, 1880, 2500),
                          oscuridad=0.74, desenfoque=16)
    R = fuente("rotulo", 34); T2 = fuente("titulo", 76); T3 = fuente("titulo", 68); C = fuente("cursiva", 58)
    cab = capa_lineas([("La primera línea", R, DORADO_CLARO, 0)], 300)
    l1 = capa_lineas([("«Nadie habría creído,", T2, "oro", 100), ("en los últimos años", T3, "oro", 90),
                      ("del siglo XIX,", T3, "oro", 90), ("que este mundo", T3, "oro", 90),
                      ("estaba siendo observado…»", T3, "oro", 0)], 1130)
    l2 = capa_lineas([("«…por inteligencias", T2, "oro", 100), ("superiores a la del hombre", T3, "oro", 120),
                      ("y, sin embargo,", C, CREMA, 76), ("tan mortales como la suya.»", C, CREMA, 0)], 1180)
    l3 = capa_lineas([("H. G. Wells, 1897.", T2, "oro", 120), ("Warwick Goble dibujó", C, CREMA, 76),
                      ("a sus marcianos.", C, CREMA, 0)], 1230)

    def e1(tl, seg):  # gancho: el rayo calórico, con la frase ya empezada en el fotograma 0
        img = base_rgba(acabar(encuadre(rayo, tl / 5.4, 1.0, 1.14, (0.5, 0.4), (0.6, 0.35)), seg, int(seg * FPS)))
        marco_v(img)
        img.alpha_composite(cab[0])
        revelar(img, l1, tl + 0.6, retardo=0.42)
        return img

    def e2(tl, seg):
        img = base_rgba(acabar(encuadre(marciano, tl / 4.8, 1.05, 1.18, (0.5, 0.45), (0.6, 0.6)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l2, tl - 0.2, retardo=0.38)
        return img

    def e3(tl, seg):
        img = base_rgba(acabar(encuadre(uno, tl / 3.6, 1.0, 1.08, (0.5, 0.3), (0.5, 0.35)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l3, tl - 0.1, retardo=0.38)
        return img

    e4 = cierre_gabinete(fondo, R3 / "la-guerra-de-los-mundos_frente.jpg", R3 / "la-guerra-de-los-mundos_lomo.jpg",
                         "La guerra de los mundos", "Archivo Arcano VII  ·  Tapa dura ilustrada",
                         "Lee el principio en elgabinetenegro.com")
    return [(5.4, e1), (4.8, e2), (3.6, e3), (6.4, e4)], [(3, 2.3)]


# ------------------------------------------------------------ reel: El fantasma de la Ópera · serie «Expediente real» (3-1-2027)
def reel_fantasma():
    R3 = RECURSOS / "3d"
    ilu = N / "el-fantasma-de-la-opera_ilustracion.png"
    barca = preparar_arte(ilu, 1300, 2300, caja=(130, 40, 890, 1385), oscuridad=0.05, color=True)
    fuego = preparar_arte(N / "el-fantasma-de-la-opera_lamina_cabeza-de-fuego.jpg", 1300, 2300, oscuridad=0.25, color=True)
    roja = preparar_arte(N / "el-fantasma-de-la-opera_lamina_muerte-roja.jpg", 1300, 2300, caja=(60, 60, 1640, 2855),
                         oscuridad=0.42, color=True)
    fondo = preparar_arte(ilu, 1300, 2300, caja=(130, 40, 890, 1385), oscuridad=0.6, desenfoque=16, color=True)
    R = fuente("rotulo", 34); T2 = fuente("titulo", 76); C = fuente("cursiva", 58)
    cab = capa_lineas([("Expediente real", R, DORADO_CLARO, 0)], 300)
    l1 = capa_lineas([("Bajo la Ópera de París", T2, "oro", 102), ("hay agua de verdad.", T2, "oro", 0)], 1420)
    l2 = capa_lineas([("Una enorme cisterna,", T2, "oro", 110), ("en el último sótano,", C, CREMA, 76),
                      ("donde todavía entrenan", C, CREMA, 76), ("los bomberos.", C, CREMA, 0)], 1230)
    l3 = capa_lineas([("Gaston Leroux", T2, "oro", 104), ("la convirtió en el lago", C, CREMA, 76),
                      ("del fantasma.", C, CREMA, 0)], 1290)

    mano = clip_en_mano(RECURSOS / "en-mano" / "el-fantasma-de-la-opera_tg.mp4")
    l0 = capa_lineas([("«El fantasma de la Ópera", fuente("titulo", 70), "oro", 90), ("existió.»", fuente("titulo", 70), "oro", 0)], 235)

    def e0(tl, seg):  # gancho: el libro en la mano y la primera frase de la novela
        img = base_rgba(mano(tl) + GRANOS[int(seg * FPS) % len(GRANOS)] * 0.5)
        marco_v(img)
        revelar(img, l0[:1], tl + 0.8)
        revelar(img, l0[1:], tl - 0.5)
        return img

    def e1(tl, seg):  # la barca y el farol rojo
        img = base_rgba(acabar(encuadre(barca, tl / 3.8, 1.0, 1.14, (0.5, 0.45), (0.5, 0.42)), seg, int(seg * FPS)))
        marco_v(img)
        img.alpha_composite(cab[0])
        revelar(img, l1, tl + 0.8, retardo=0.35)
        return img

    def e2(tl, seg):
        img = base_rgba(acabar(encuadre(fuego, tl / 5.0, 1.05, 1.18, (0.4, 0.3), (0.55, 0.35)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l2, tl - 0.2, retardo=0.38)
        return img

    def e3(tl, seg):
        img = base_rgba(acabar(encuadre(roja, tl / 4.0, 1.0, 1.12, (0.45, 0.5), (0.4, 0.55)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l3, tl - 0.1, retardo=0.38)
        return img

    e4 = cierre_gabinete(fondo, R3 / "el-fantasma-de-la-opera_frente.jpg", R3 / "el-fantasma-de-la-opera_lomo.jpg",
                         "El fantasma de la Ópera", "Archivo Arcano VIII  ·  Tapa dura ilustrada",
                         "Lee el principio en elgabinetenegro.com")
    return [(4.0, e0), (3.8, e1), (4.6, e2), (3.8, e3), (6.4, e4)], [(4, 2.3)]


# ------------------------------------------------------------ reel: El libro de los objetos malditos · serie «Tres ingredientes» (9-1-2027)
def reel_objetos():
    R3 = RECURSOS / "3d"
    tapa = R3 / "el-libro-de-los-objetos-malditos_frente.jpg"
    ilu = N / "el-libro-de-los-objetos-malditos_ilustracion.jpg"  # la ilustración de cubierta, sin rótulos
    todo = preparar_arte(ilu, 1300, 2300, caja=(380, 40, 1320, 1700), oscuridad=0.25, color=True)
    pata = preparar_arte(ilu, 1300, 2300, caja=(540, 720, 1120, 1746), oscuridad=0.12, color=True)
    botella = preparar_arte(ilu, 1300, 2300, caja=(30, 460, 500, 1292), oscuridad=0.12, color=True)
    huevo = preparar_arte(ilu, 1300, 2300, caja=(1090, 950, 1460, 1605), oscuridad=0.12, color=True)
    fondo = preparar_arte(ilu, 1300, 2300, caja=(380, 40, 1320, 1700), oscuridad=0.6, desenfoque=16, color=True)
    R = fuente("rotulo", 34); T1 = fuente("titulo", 92); T2 = fuente("titulo", 78); C = fuente("cursiva", 58)
    l0 = capa_lineas([("Tres objetos.", T1, "oro", 116), ("No aceptes ninguno.", T1, "oro", 0)], 420)

    def texto(num, titulo, a, b, autor):
        return capa_lineas([(num, fuente("titulo", 70), DORADO_CLARO, 100), (titulo, T2, "oro", 108), (a, C, CREMA, 76),
                            (b, C, CREMA, 88), (autor, R, DORADO_CLARO, 0)], 1290)

    ls = [texto("I", "La pata de mono", "Concede tres deseos.", "Y los cobra.", "W. W. Jacobs"),
          texto("II", "La botella del diablo", "Hay que venderla siempre", "por menos de lo que costó.", "R. L. Stevenson"),
          texto("III", "El huevo de cristal", "Dentro se ve otro mundo.", "Y algo que devuelve la mirada.", "H. G. Wells")]

    def e0(tl, seg):
        img = base_rgba(acabar(encuadre(todo, tl / 3.4, 1.0, 1.14, (0.5, 0.5), (0.5, 0.55)), seg, int(seg * FPS)))
        marco_v(img)
        revelar(img, l0, tl + 0.8, retardo=0.6)
        return img

    def objeto(arte, capas, z0, z1):
        def e(tl, seg):
            img = base_rgba(acabar(encuadre(arte, tl / 4.2, z0, z1, (0.5, 0.5), (0.5, 0.56)), seg, int(seg * FPS)))
            marco_v(img)
            revelar(img, capas, tl - 0.1, retardo=0.3)
            return img
        return e

    e4 = cierre_gabinete(fondo, tapa, R3 / "el-libro-de-los-objetos-malditos_lomo.jpg", "El libro de los objetos malditos",
                         "Archivo Arcano III  ·  Tapa dura ilustrada", "Lee el principio en elgabinetenegro.com")
    return [(3.0, e0), (3.9, objeto(pata, ls[0], 1.0, 1.12)), (4.1, objeto(botella, ls[1], 1.12, 1.0)),
            (4.1, objeto(huevo, ls[2], 1.0, 1.12)), (6.4, e4)], [(4, 2.3)]


REELS = {
    "objetos": (reel_objetos, "publicaciones/2027-01-04_semana/2027-01-09_reel_objetos_v2.mp4", 18.4),
    "guerra": (reel_guerra, "publicaciones/2026-12-28_semana/2027-01-01_reel_guerra_mundos_v2.mp4", 17.6),
    "fantasma": (reel_fantasma, "publicaciones/2026-12-28_semana/2027-01-03_reel_fantasma_opera_v3.mp4", 19.6),
    "tapon": (reel_tapon, "publicaciones/2027-01-04_semana/2027-01-07_reel_tapon_v3.mp4", 17.2),
    "amarillo": (reel_amarillo, "publicaciones/2026-12-28_semana/2026-12-28_reel_rey_amarillo.mp4", 16.8),
    "puertas": (reel_puertas, "publicaciones/2026-12-28_semana/2026-12-30_reel_cual_abririas_v2.mp4", 16.0),
    "licantropos": (reel_licantropos, "publicaciones/2026-12-07_semana/2026-12-11_reel_licantropos.mp4", 15.0),
    "lovecraft": (reel_lovecraft, "publicaciones/2026-12-14_semana/2026-12-14_reel_lovecraft.mp4", 16.5),
    "hoffmann": (reel_hoffmann, "publicaciones/2026-12-14_semana/2026-12-17_reel_hoffmann.mp4", 17.8),
    "makt": (reel_makt, "publicaciones/2026-12-21_semana/2026-12-22_reel_makt.mp4", 18.6),
}

if __name__ == "__main__":
    for nombre in sys.argv[1:] or REELS:
        f, ruta, port = REELS[nombre]
        r = f()
        escenas, sellos = r if isinstance(r, tuple) else (r, ())
        render(escenas, RAIZ / ruta, portada_seg=port, sellos=sellos)
