import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from estilo import *
from PIL import Image, ImageDraw, ImageEnhance
from pathlib import Path
OUT = RAIZ / "publicaciones/campanas/2026-12-15_bookstagrammers"; OUT.mkdir(parents=True, exist_ok=True)
N = RECURSOS / "novedades"
KW = "PIEZA"

def lista(img, x, y, items, f, paso=34, ancho=760):
    d = ImageDraw.Draw(img)
    for t in items:
        rombo(d, x, y + f.size * 0.62, 8)
        y = parrafo(img, x + 30, y, t, f, ancho_max=ancho, interlinea=1.2, anchor="la") + paso
    return y

def s1():
    f = Image.open(RECURSOS / "bookstagrammers_fondo.png").convert("RGBA")
    f = f.resize((1080, 1620), Image.LANCZOS).crop((0, 270, 1080, 1620))
    f = ImageEnhance.Brightness(f).enhance(0.95)
    img = lienzo(semilla=91); img.alpha_composite(f)
    # oscurecer arriba para el texto
    g = Image.new("L", (1, H)); 
    for y in range(H): g.putpixel((0, y), int(max(0, 1 - y / 640) * 200))
    capa = Image.new("RGBA", (W, H), NEGRO + (0,)); capa.putalpha(g.resize((W, H)))
    img.alpha_composite(capa)
    marco(img)
    rotulo(img, (W/2, 120), "El Gabinete Negro busca", 24)
    texto_dorado(img, (W/2, 215), "Lectores", fuente("titulo", 110))
    texto_dorado(img, (W/2, 330), "de lo oscuro", fuente("titulo", 96))
    separador(img, W/2, 410)
    parrafo(img, W/2, 440, "¿Reseñas terror, misterio o rarezas olvidadas?", fuente("cursiva", 40), color=CREMA, ancho_max=860)
    rotulo(img, (W/2, 1285), "Desliza", 20, color=CREMA, espaciado=8)
    return img

def s2():
    img = lienzo(brillo_verde=(0.4, 0.45), intensidad=0.6, semilla=92); marco(img)
    rotulo(img, (W/2, 120), "I  ·  Lo que buscamos", 22)
    texto_dorado(img, (W/2, 215), "¿Eres de los nuestros?", fuente("titulo", 72))
    separador(img, W/2, 290)
    lista(img, 150, 360, [
        "Una cuenta dedicada a los libros: bookstagram, booktok o blog.",
        "Que leas y reseñes terror, misterio, gótico o ficción extraña.",
        "Que leas en digital: el ejemplar va en EPUB, que también se abre en Kindle.",
        "Que tu cuenta sea pública y publiques con regularidad.",
    ], fuente("texto_bold", 44), paso=40, ancho=780)
    parrafo(img, W/2, 1090, "No importa cuántos seguidores tengas: importa cómo lees.", fuente("cursiva", 38), color=DORADO_CLARO, ancho_max=880)
    logo_pie(img, y=1262, ancho=210)
    return img

def s3():
    img = lienzo(brillo_verde=(0.5, 0.55), intensidad=0.65, semilla=93); marco(img)
    rotulo(img, (W/2, 120), "II  ·  Lo que te ofrecemos", 22)
    texto_dorado(img, (W/2, 215), "Una pieza, a tu elección", fuente("titulo", 68))
    separador(img, W/2, 290)
    tapas = ["makt-myrkranna", "el-peligro-azul", "lo-que-yace-eternamente", "noche-de-difuntos", "el-libro-de-los-licantropos"]
    xs = [190, 345, 540, 735, 890]; angs = [7, 3, 0, -3, -7]; ys = [540, 525, 515, 525, 540]
    for i in [0, 4, 1, 3, 2]:
        portada(img, N / f"{tapas[i]}_portada.jpg", (xs[i], ys[i]), 330 if i != 2 else 360, angulo=angs[i])
    lista(img, 150, 760, [
        "El ejemplar digital de una de nuestras novedades.",
        "Tu reseña, compartida en nuestras historias y en el destacado «Reseñas».",
        "Prioridad en los próximos lanzamientos.",
    ], fuente("texto_bold", 42), paso=30, ancho=780)
    logo_pie(img, y=1262, ancho=210)
    return img

def s4():
    img = lienzo(brillo_verde=(0.55, 0.4), intensidad=0.6, semilla=94); marco(img)
    rotulo(img, (W/2, 120), "III  ·  Cómo funciona", 22)
    texto_dorado(img, (W/2, 215), "Cinco pasos", fuente("titulo", 80))
    separador(img, W/2, 290)
    pasos = [f"Comenta {KW} en esta publicación.", "Te escribimos por mensaje privado.",
             "Eliges el libro que te llame.", "Recibes el EPUB en tu correo.",
             "Publicas tu reseña en seis semanas, con tu opinión sincera."]
    d = ImageDraw.Draw(img); y = 370; fn = fuente("titulo", 52); ft = fuente("texto_bold", 44)
    for i, t in enumerate(pasos, 1):
        texto_dorado(img, (175, y + 26), str(i), fn)
        y = parrafo(img, 240, y, t, ft, ancho_max=700, interlinea=1.2, anchor="la") + 70
    parrafo(img, W/2, 1110, "Sincera de verdad: no pedimos reseñas positivas.", fuente("cursiva", 36), color=DORADO_CLARO, ancho_max=880)
    logo_pie(img, y=1262, ancho=210)
    return img

def s5():
    img = lienzo(brillo_verde=(0.5, 0.5), intensidad=0.75, semilla=95); marco(img)
    m = monograma(200); img.alpha_composite(m, ((W - 200)//2, 150))
    rotulo(img, (W/2, 430), "Para entrar en el Gabinete", 24)
    texto_dorado(img, (W/2, 520), "Comenta", fuente("titulo", 84))
    texto_dorado(img, (W/2, 665), KW, fuente("titulo", 170), espaciado=0)
    separador(img, W/2, 780)
    parrafo(img, W/2, 815, "y te escribimos por privado.", fuente("cursiva", 46), color=CREMA, ancho_max=880)
    parrafo(img, W/2, 1010, "No publicamos libros. Rescatamos piezas.", fuente("cursiva", 38), color=DORADO_CLARO, ancho_max=880)
    logo_pie(img, y=1262, ancho=210)
    return img

for i, fn in enumerate([s1, s2, s3, s4, s5], 1):
    guardar_ = fn().convert("RGB"); p = OUT / f"bookstagrammers_{i}.jpg"
    guardar_.save(p, "JPEG", quality=93, optimize=True, progressive=True); print(p)
