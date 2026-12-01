"""Revisa las páginas de colección y la de inicio contra la tienda (ejecutar en cada revisión semanal).

Uso: python3.13 scripts/revisar_web.py
Detecta, en cada página de colección:
- libros de la colección (según la tienda) cuyo ASIN de tapa (blanda o dura) no aparece en la página;
- botones de Amazon con un ASIN que no es la tapa de ningún libro (p. ej. el del ebook o el de otro título);
- ASIN repetidos (tarjetas duplicadas);
- «Próximamente» y botones «Comprar en Amazon» sin enlace.
Las páginas son de Elementor y no se pueden editar por API: el informe es para el responsable.
"""
import html
import json
import re
import subprocess
from collections import Counter

BASE = "https://elgabinetenegro.com"
PAGINAS = {
    "coleccion-limite-abisal": "Colección Límite Abisal",
    "coleccion-camara-sellada": "Colección Cámara Sellada",
    "coleccion-archivo-arcano": "Colección Archivo Arcano",
    "archivo-lupin": "Colección Archivo Lupin",
}


def get(url, auth=False):
    cmd = ["curl", "-s", url] + (["-u", "x:x"] if auth else [])
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def main():
    prods = json.loads(get(f"{BASE}/wp-json/wc/v3/products?per_page=100&status=publish"
                           "&_fields=id,name,slug,categories,external_url,short_description", auth=True))
    tapa, otros, por_cat = {}, {}, {}
    for p in prods:
        nombre = html.unescape(p["name"])
        tb = re.findall(r"dp/(B0[A-Z0-9]+)", p["external_url"] or "")
        if tb:
            tapa[tb[0]] = nombre
        for a in re.findall(r"dp/(B0[A-Z0-9]+)", p["short_description"]):
            otros.setdefault(a, nombre)
        for c in p["categories"]:
            por_cat.setdefault(c["name"], []).append((nombre, tb[0] if tb else None, p["short_description"], p["slug"]))
    for slug, cat in PAGINAS.items():
        t = get(f"{BASE}/{slug}/")
        asins = re.findall(r'href="https://www\.amazon\.es/dp/(B0[A-Z0-9]+)', t)
        print(f"\n## {slug}")
        for nombre, tb, corto, slug_p in por_cat.get(cat, []):
            alternativas = {tb} | set(re.findall(r"amazon\.es/dp/(B0[A-Z0-9]+)", corto))
            if tb and not (alternativas & set(asins)) and f"/tienda/{slug_p}/" not in t:
                print(f"- FALTA en la página: {nombre} (tapa {tb})")
        for a, n in Counter(asins).items():
            if n > 1:
                print(f"- REPETIDO {n} veces: {a} ({tapa.get(a, otros.get(a, '?'))})")
        for a in set(asins):
            if a not in tapa:
                print(f"- ENLACE que no es una tapa de la tienda: {a} ({'es ' + otros[a] if a in otros else 'desconocido'})")
        texto = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)))
        if "Próximamente" in texto:
            print("- Hay «Próximamente» en la página: comprobar si ese libro ya está a la venta.")
        sin_enlace = len(re.findall(r'<a class="elementor-button[^"]*"(?![^>]*href)[^>]*>', t))
        if sin_enlace:
            print(f"- {sin_enlace} botón(es) sin enlace.")
        for corto in re.findall(r'href="(https://(?:amzn\.to|link\.amazon)/[^"]+)"', t):
            print(f"- Enlace acortado (mejor amazon.es/dp/ASIN): {corto}")


if __name__ == "__main__":
    main()
