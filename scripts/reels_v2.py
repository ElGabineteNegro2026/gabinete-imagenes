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
from estilo import (CREMA, DORADO, DORADO_CLARO, MARCA, NEGRO, RAIZ, RECURSOS, VERDE, duotono, fuente,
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


# ------------------------------------------------------------ libro en 3D (firma del Gabinete)
def _coef_perspectiva(dst, src):
    """Coeficientes de Image.PERSPECTIVE que llevan el cuadrilátero dst (salida) al src (entrada)."""
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    return np.linalg.solve(np.array(A, float), np.array(b, float))


def _cara(textura, quad, tam, luz):
    w, h = textura.size
    c = _coef_perspectiva(quad, [(0, 0), (w, 0), (w, h), (0, h)])
    im = textura.transform(tam, Image.PERSPECTIVE, tuple(c), Image.BICUBIC)
    m = Image.new("L", tam, 0)
    ImageDraw.Draw(m).polygon(quad, fill=255)
    if luz != 1:
        im = Image.eval(im.convert("RGB"), lambda v: int(min(255, v * luz))).convert("RGBA")
    im.putalpha(m)
    return im


_TEX = {}


def libro_3d(frente, lomo, angulo, alto=1100, grosor=None, ss=1.5):
    """Tapa dura en 3D girando sobre su eje vertical. angulo < 0 enseña el lomo; > 0, el canto de las páginas.
    frente y lomo: rutas a las caras (la del lomo sale de la cubierta completa de KDP). Devuelve RGBA recortada."""
    clave = (str(frente), str(lomo), alto)
    if clave not in _TEX:
        F = Image.open(frente).convert("RGBA")
        L = Image.open(lomo).convert("RGBA")
        H = int(alto * ss); Wf = int(F.width * H / F.height)
        F = F.resize((Wf, H), Image.LANCZOS)
        D = grosor or int(L.width * H / L.height)
        L = L.resize((D, H), Image.LANCZOS)
        P = Image.new("RGBA", (D, H), (214, 202, 172, 255))  # canto de las páginas, con rayado
        dp = ImageDraw.Draw(P)
        for x in range(0, D, 3):
            dp.line([(x, 0), (x, H)], fill=(178, 166, 138, 255))
        _TEX[clave] = (F, L, P, Wf, H, D)
    F, L, P, w, h, d = _TEX[clave]
    th = math.radians(angulo)
    foco = h * 3.2
    lado = int(max(w, d) * 1.6 + h * 0.2)
    tam = (lado, int(h * 1.25))
    cx, cy = tam[0] / 2, tam[1] / 2

    def proy(x, y, z):
        xr = x * math.cos(th) + z * math.sin(th)
        zr = -x * math.sin(th) + z * math.cos(th)
        s = foco / (foco + zr)
        return (cx + xr * s, cy + y * s), zr

    def esquinas(pts):
        return [proy(*p)[0] for p in pts]

    hy = h / 2
    caras = []
    # frente (z = -d/2), normal (0,0,-1)
    caras.append((F, esquinas([(-w / 2, -hy, -d / 2), (w / 2, -hy, -d / 2), (w / 2, hy, -d / 2), (-w / 2, hy, -d / 2)]),
                  -math.cos(th), 1.0))
    # lomo (x = -w/2), normal (-1,0,0) -> z' = sin(th)
    caras.append((L, esquinas([(-w / 2, -hy, d / 2), (-w / 2, -hy, -d / 2), (-w / 2, hy, -d / 2), (-w / 2, hy, d / 2)]),
                  math.sin(th), 0.78))
    # canto de páginas (x = +w/2), normal (1,0,0) -> z' = -sin(th)
    caras.append((P, esquinas([(w / 2, -hy, -d / 2), (w / 2, -hy, d / 2), (w / 2, hy, d / 2), (w / 2, hy, -d / 2)]),
                  -math.sin(th), 0.9))
    out = Image.new("RGBA", tam, (0, 0, 0, 0))
    # sombra en el suelo
    sombra = Image.new("L", tam, 0)
    ImageDraw.Draw(sombra).ellipse([cx - w * 0.55, cy + hy * 0.93, cx + w * 0.55, cy + hy * 1.07], fill=190)
    sombra = sombra.filter(ImageFilter.GaussianBlur(h * 0.03))
    capa = Image.new("RGBA", tam, (0, 0, 0, 255)); capa.putalpha(sombra)
    out.alpha_composite(capa)
    for tex, quad, nz, base in sorted(caras, key=lambda c: c[2], reverse=True):
        if nz >= -0.02:   # de espaldas a la cámara
            continue
        luz = base * (0.82 + 0.18 * min(1, -nz))
        out.alpha_composite(_cara(tex, [(x, y) for x, y in quad], tam, luz))
    # brillo que barre la tapa según el giro
    fq = caras[0][1]
    if caras[0][2] < 0:
        m = Image.new("L", tam, 0)
        ImageDraw.Draw(m).polygon(fq, fill=255)
        xs = np.arange(tam[0], dtype=np.float32)[None, :]
        centro = cx + (angulo / 40) * w * 0.9
        banda = np.exp(-((xs - centro) / (w * 0.22)) ** 2) * 34
        brillo = Image.fromarray(np.repeat(banda, tam[1], 0).astype(np.uint8), "L")
        brillo = Image.fromarray(np.minimum(np.asarray(brillo), np.asarray(m)).astype(np.uint8))
        luzc = Image.new("RGBA", tam, (255, 240, 210, 0)); luzc.putalpha(brillo)
        out.alpha_composite(luzc)
    out = out.crop(out.getbbox())
    return out.resize((int(out.width / ss), int(out.height / ss)), Image.LANCZOS)


def sello_lacre(diam=200):
    """Sello de lacre con el monograma: la firma de cierre de cada reel («Rescatamos piezas»)."""
    s = diam * 2
    r = np.random.default_rng(4)
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    ang = np.arctan2(yy - s / 2, xx - s / 2)
    rad = np.hypot(xx - s / 2, yy - s / 2)
    borde = s * 0.45 + s * 0.018 * np.sin(ang * 7 + 1) + s * 0.01 * np.sin(ang * 13)
    a = np.clip((borde - rad) / 3, 0, 1)
    rel = np.clip(1 - rad / borde, 0, 1)
    base = np.stack([96 + 70 * rel, 14 + 16 * rel, 16 + 14 * rel], -1)
    anillo = np.exp(-((rad - s * 0.33) / (s * 0.012)) ** 2)[..., None] * 40
    base = base - anillo + r.normal(0, 3, (s, s, 1))
    img = Image.fromarray(np.clip(np.concatenate([base, a[..., None] * 255], -1), 0, 255).astype(np.uint8), "RGBA")
    mono = Image.open(MARCA / "monograma.png").convert("RGBA").resize((int(s * 0.46),) * 2, Image.LANCZOS)
    alfa = mono.getchannel("A")
    oro = Image.new("RGBA", mono.size, DORADO_CLARO + (255,)); oro.putalpha(alfa.point(lambda v: int(v * 0.85)))
    sombra = Image.new("RGBA", mono.size, (40, 0, 0, 255)); sombra.putalpha(alfa.point(lambda v: int(v * 0.7)))
    o = (s - mono.width) // 2
    img.alpha_composite(sombra, (o + 3, o + 4)); img.alpha_composite(oro, (o, o))
    sh = Image.new("RGBA", (s + 40, s + 40), (0, 0, 0, 0))
    sm = Image.new("L", sh.size, 0); sm.paste(img.getchannel("A"), (26, 30))
    sh.putalpha(sm.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.7)))
    sh.alpha_composite(img, (20, 20))
    return sh.resize((diam + 20, diam + 20), Image.LANCZOS)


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


def cierre_gabinete(fondo, frente, lomo, titulo, linea1, linea2, alto_libro=1000, y_libro=900, dur=6.0, t_sello=2.3):
    """Cierre común de todos los reels: el libro en 3D gira hasta quedar de frente (enseña el lomo de paso),
    cae el sello de lacre y aparecen título, colección y llamada. Devuelve la función de escena."""
    sello = sello_lacre(190)
    l_t = capa_lineas([(titulo, fuente("titulo", 84 if len(titulo) < 24 else 70), "oro", 0)], 250)
    l_b = capa_lineas([(linea1, fuente("rotulo", 34), DORADO_CLARO, 70), (linea2, fuente("cursiva", 56), CREMA, 0)], 1560)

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
        logo_v(img, alfa=suave((tl - 2.8) / 0.5))
        return img
    return e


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


REELS = {
    "licantropos": (reel_licantropos, "publicaciones/2026-12-07_semana/2026-12-11_reel_licantropos.mp4", 15.0),
    "lovecraft": (reel_lovecraft, "publicaciones/2026-12-14_semana/2026-12-14_reel_lovecraft.mp4", 16.5),
}

if __name__ == "__main__":
    for nombre in sys.argv[1:] or REELS:
        f, ruta, port = REELS[nombre]
        r = f()
        escenas, sellos = r if isinstance(r, tuple) else (r, ())
        render(escenas, RAIZ / ruta, portada_seg=port, sellos=sellos)
