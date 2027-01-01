# Fichas de libro · formato estándar (27-12-2026)

Todas las fichas de los libros usan el diseño de `web/snippets/gabinete-ficha-libro.php` (Code Snippets). Se aplica solo a los
productos de las categorías «coleccion-…»; el cuaderno y el curso quedan fuera.

**Qué sale de WooCommerce**: precio, enlace de Amazon y formato principal (texto del botón, «Tapa dura | 27,95€»); los demás
formatos (enlaces «eBook | 4,99€» y «Audio Libro | 3,99€» de la descripción corta o larga); sinopsis y descripción.

**Qué sale de `catalogo.json`** (clave = ID del producto): título corto, autor, subtítulo, volumen, libro en 3D, láminas o páginas
interiores con su pie, fragmento para leer y datos de la edición. `sinopsis` y `obra` son opcionales: sustituyen a los textos de la tienda.

## Añadir un libro nuevo
1. Publicar el producto en su colección, como siempre. Ya sale con este diseño, con la portada de la tienda.
2. Para completarlo, añadir su bloque a `catalogo.json` y sus imágenes a `img/`:
   - `…_libro-3d.webp`: `libro_3d()` de `scripts/estilo.py`, ángulo -24, 800 px de ancho, con portada y lomo de la cubierta de KDP;
   - dos láminas (o la primera página del relato y la del apéndice) a 900 px de ancho, en webp.
   En `generar/` están los scripts con los que se hizo el catálogo (de referencia: usan rutas de trabajo temporales).
3. Subirlo y poner el SHA de ese commit en `GABINETE_FICHA_VERSION`, en el fragmento de Code Snippets.
4. Al entrar en el escritorio se importan los datos y se copian las imágenes a la biblioteca. Vaciar la caché (LiteSpeed y CDN de Hostinger).

El fragmento de texto no debe desvelar la trama. Las láminas de los expedientes y del apéndice, tampoco.

Si una imagen se queda sin copiar (WooCommerce → Estado → Acciones programadas → «gabinete_ficha_copiar», fallida), basta con repetir los
pasos 3 y 4 con un commit más reciente: vuelve a lanzar la copia y se salta las que ya están.

Al sustituir una imagen que ya se publicó (por ejemplo, el libro en 3D de una reedición), hay que darle un nombre nuevo: las copias se
guardan por nombre de archivo y, con el mismo nombre, la web seguiría enseñando la anterior.
