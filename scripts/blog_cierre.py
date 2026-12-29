"""Cierre fijo de las entradas del blog: portada del libro, «Ver en la tienda» y episodio del podcast.
Inserta o sustituye el bloque entre <!-- gabinete-cierre --> y <!-- /gabinete-cierre -->.
Uso: python3 scripts/blog_cierre.py [id ...]   (sin ids: todas las de MAPA). Guarda copia previa en web/copias/."""
import json, re, subprocess, sys, datetime, html
from pathlib import Path

B = "https://elgabinetenegro.com/wp-json/wp/v2/"
STORE = "https://elgabinetenegro.com/wp-json/wc/store/v1/products?per_page=100"
COPIAS = Path(__file__).resolve().parent.parent / "web" / "copias"
EP = {
    "I": ("Archivos Prohibidos I · El Rey de Amarillo: el libro que no debía existir", "https://www.ivoox.com/rey-amarillo-libro-no-audios-mp3_rf_174078184_1.html"),
    "II": ("Archivos Prohibidos II · Lovecraft y el abismo", "https://www.ivoox.com/lovecraft-abismo-dagon-cthulhu-e-innsmouth-audios-mp3_rf_175022533_1.html"),
    "III": ("Archivos Prohibidos III · Poe y el nacimiento del terror psicológico", "https://www.ivoox.com/edgar-allan-poe-nacimiento-del-terror-audios-mp3_rf_177808828_1.html"),
    "IV": ("Archivos Prohibidos IV · Casas malditas", "https://www.ivoox.com/casas-malditas-miedo-a-casa-en-audios-mp3_rf_182349407_1.html"),
    "V": ("Archivos Prohibidos V · Drácula: los manuscritos perdidos de Bram Stoker", "https://www.ivoox.com/dracula-manuscritos-perdidos-bram-stoker-audios-mp3_rf_183720193_1.html"),
    "VI": ("Archivos Prohibidos VI · Hombres lobo reales", "https://www.ivoox.com/hombres-lobo-reales-jean-grenier-romasanta-los-audios-mp3_rf_184673935_1.html"),
    None: ("Archivos Prohibidos, nuestro podcast", "https://elgabinetenegro.com/podcast/"),
}
# id de entrada: (slug del producto o dict propio, episodio)
MAPA = {
    1683: ("arsene-lupin-caballero-ladron-el-archivo-lupin", None),
    1500: ("la-guerra-de-los-mundos", None),
    1477: ("el-huesped-de-dracula", "V"),
    1478: ({"nombre": "Carmilla · Bibliotheca Arcana", "linea": "Edición de coleccionista · 50 ejemplares numerados",
            "url": "https://elgabinetenegro.com/carmilla-bibliotheca-arcana/", "boton": "Apúntate a la lista de espera",
            "img": "https://elgabinetenegro.com/wp-content/uploads/2026/12/carmilla-bibliotheca-arcana-libro-300x300.jpg",
            "alt": "Carmilla, Bibliotheca Arcana, en tapa dura ilustrada", "rotulo": "Bibliotheca Arcana · próximamente"}, "V"),
    1374: ({"nombre": "La librería del Gabinete", "linea": "Cámara Sellada · Límite Abisal · Archivo Arcano · Archivo Lupin",
            "url": "https://elgabinetenegro.com/libreria/", "boton": "Ver la librería", "img": None, "alt": "",
            "rotulo": "Todas nuestras piezas"}, None),
    1345: ("el-mar-de-las-tinieblas-relatos-de-horror-maritimo", "II"),
    1308: ("makt-myrkranna-los-poderes-de-la-oscuridad", "V"),
    1293: ("el-gran-dios-pan", "II"),
    1187: ("los-muertos-y-los-invisibles-doce-historias-de-lo-inexplicable", "I"),
    1020: ("el-papel-amarillo-y-otros-relatos-inquietantes", "III"),
    1017: ("el-libro-de-las-casas-encantadas", "IV"),
    1012: ("arsene-lupin-caballero-ladron-el-archivo-lupin", None),
    998: ("el-rey-de-amarillo-relatos-completos-del-mito-prohibido-del-horror-cosmico-y-la-carcosa", "I"),
}


def curl(*a):
    return json.loads(subprocess.run(["curl", "-s", *a], capture_output=True, text=True).stdout)


def bloque(lib, ep):
    t, u = EP[ep]
    img = (f'<div style="flex:0 0 150px"><a href="{lib["url"]}"><img src="{lib["img"]}" alt="{html.escape(lib["alt"])}" width="150" '
           f'style="width:150px;height:auto;display:block;box-shadow:0 10px 24px rgba(0,0,0,.6)" /></a></div>') if lib["img"] else ""
    escucha = "Escucha también" if ep else "Y si prefieres escuchar"
    return f"""<!-- gabinete-cierre -->
<div class="gabinete-cierre" style="clear:both;margin:56px 0 24px;padding:28px;border:1px solid #C4BF60;background:#0C1F1A;display:flex;flex-wrap:wrap;gap:28px;align-items:center">
{img}<div style="flex:1;min-width:220px">
<p style="margin:0 0 8px;font-size:12px;letter-spacing:3px;text-transform:uppercase;color:#C4BF60">{lib["rotulo"]}</p>
<p style="margin:0 0 6px;font-size:24px;line-height:1.2;color:#F2F0E7"><strong>{html.escape(lib["nombre"])}</strong></p>
<p style="margin:0 0 18px;color:#CECEC3">{html.escape(lib["linea"])}</p>
<p style="margin:0"><a href="{lib["url"]}" style="display:inline-block;padding:13px 24px;background:#C4BF60;color:#080D0C;text-decoration:none;font-weight:600;letter-spacing:1px;text-transform:uppercase;font-size:14px">{lib["boton"]}</a></p>
<p style="margin:20px 0 0;color:#CECEC3">{escucha}: <a href="{u}" style="color:#C4BF60">{html.escape(t)}</a></p>
</div></div>
<!-- /gabinete-cierre -->""".replace("\n", "")


def main(ids):
    prods = {p["permalink"].rstrip("/").split("/")[-1]: p for p in curl(STORE)}
    hoy = datetime.date.today().isoformat()
    for pid in ids:
        ref, ep = MAPA[pid]
        if isinstance(ref, str):
            p = prods[ref]
            col = ", ".join(c["name"].replace("Colección ", "") for c in p["categories"])
            lib = {"nombre": html.unescape(p["name"]), "linea": f"Colección {col}", "url": p["permalink"],
                   "boton": "Ver en la tienda", "img": p["images"][0]["src"] if p["images"] else None,
                   "alt": f"Portada de {html.unescape(p['name'])}", "rotulo": "Esta pieza está en el Gabinete"}
        else:
            lib = ref
        post = curl(f"{B}posts/{pid}?context=edit&_fields=id,content,status")
        c = post["content"]["raw"]
        (COPIAS / f"post_{pid}_{hoy}_antes_cierre.html").write_text(c)
        c = re.sub(r"\n*<!-- gabinete-cierre -->.*?<!-- /gabinete-cierre -->\n*", "\n\n", c, flags=re.S)
        # quitar la ficha pequeña que había al final de las entradas de diciembre (sustituida por el cierre)
        c = re.sub(r'<p><a href="[^"]+"><img class="alignleft size-medium"[^>]*/></a><strong>.*?</p>\s*', "", c, flags=re.S)
        nuevo = bloque(lib, ep)
        m = re.search(r'\n<p style="clear:both">.*?</p>\s*$', c, flags=re.S)  # pregunta final: va después del cierre
        c = (c[:m.start()] + "\n\n" + nuevo + c[m.start():]) if m else (c.rstrip() + "\n\n" + nuevo + "\n")
        r = subprocess.run(["curl", "-s", "-X", "POST", "-H", "Content-Type: application/json", "-d",
                            json.dumps({"content": c}), f"{B}posts/{pid}?_fields=id,status"], capture_output=True, text=True).stdout
        print(pid, r)


if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or list(MAPA))
