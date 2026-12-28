# Maqueta de ficha de libro · 27-12-2026 (nada aplicado en la web)
`maqueta.html` y capturas en ordenador y móvil. Encargo del responsable tras la revisión de diseño del 27-12: se mantiene el tema y se rehace la ficha (fase 1), tipografías y pie (fase 2), librería (fase 3).
- Láminas: André Castaigne (1911), Wikimedia Commons («André Castaigne Fantôme Opéra1» y «3»), en gris. Sustituir por las del libro (repositorio editorial).
- Pendiente: portada en alta resolución y lomo real; textos por aprobar.

## Plantilla de prueba (27-12-2026)
Fragmento `web/snippets/gabinete-ficha-libro.php`, limitado al producto 1503 (El fantasma de la Ópera). **Sin instalar**: lo activa el responsable en Code Snippets.
- Probado en una copia local (WordPress 7.2, WooCommerce 11.4.1 y el mismo tema) y, con los estilos de la web real, a 1366, 820, 390 y 320 px. Capturas `prueba_*.jpg`. Las otras fichas salen iguales con el fragmento activo. Se conservan los datos estructurados de producto.
- Precio, enlace de Amazon y portadas se leen de la tienda; los textos y el autor de los relacionados están en `gabinete_fichas()`. Otro libro = otro bloque.
- Imágenes en `web/fichas/img/`: libro en 3D con el lomo real (PDF de cubierta a 300 ppp) y dos láminas del libro impreso. Al activarlo se copian solas a la biblioteca de medios.
- No se usa la lámina «Christine a los pies de Erik» de la maqueta: en el interior impreso (pág. 280) el pliegue del escaneo deja a Christine sin cabeza (pendiente de decisión del responsable).
- La cabecera y el pie cambian de letra y color solo en esta ficha.

## 27-12-2026 · Publicada en todo el catálogo
Formato estándar de la tienda por decisión del responsable, con las tres mejoras (formatos con precio, fragmento, páginas interiores).
Versión 2 del fragmento activa en Code Snippets (n.º 10, «Ficha de libro (todo el catálogo)»). 52 fichas comprobadas en vivo a 1366 y 390 px.
Cómo añadir un libro: `web/fichas/LEEME.md`.

28-12-2026: corregido un fallo de la versión 2. WooCommerce guarda los botones como `[su_button]` y la API pública los devuelve ya convertidos
en enlaces, así que en la copia de prueba salían y en la web no: 40 fichas estuvieron sin enlaces de ebook y audiolibro del 27 al 28-12.
Al probar en local, guardar los textos con los `[su_button]` sin convertir.

## Fases 2 y 3 · Estilo de toda la web y librería (28-12-2026)

Encargo de Benjamín. Publicado como fragmento n.º 11 de Code Snippets, «Estilo de la web y librería» (`web/snippets/gabinete-estilo-web.php`).
- **Letras y colores**: traduce al servir la página los de Elementor, el tema y el aviso de cookies a los de la ficha. No cambia ninguna página en WordPress; desactivar el fragmento devuelve el aspecto anterior.
- Si se modifica `gabinete_estilo_css()` o la tabla de colores, hay que subir `GABINETE_ESTILO_VERSION`. Tras guardar, vaciar LiteSpeed y la CDN de Hostinger.
- **Librería** (página 34): se pinta sola con los libros publicados de las cuatro colecciones, del más nuevo al más antiguo. Lo que se cambie en esa página con Elementor no se ve mientras el fragmento esté activo.
- Los filtros tienen enlace propio: `/libreria/#limite-abisal`, `#camara-sellada`, `#archivo-arcano`, `#archivo-lupin`.
- Comprobado en la web a 1366 y 390 px: 21 páginas, las 52 fichas, el carrito y el pago.
- Página de error 404: salía vacía (solo cabecera y pie) porque faltaba un `rewind_posts()` en `gabinete-404.php`. Corregido el 28-12.

## Errata «Arthur Manchen» en El pueblo blanco (28-12-2026)

Corregida en la web a petición del responsable:
- Portada del producto 880: imagen 1666 (`portada-el-pueblo-blanco-arthur-machen.jpg`) en lugar de la 881. La librería, la categoría, la búsqueda y la imagen al compartir la toman de ahí.
- Libro en 3D: `web/fichas/img/el-pueblo-blanco-y-otros-relatos-de-lo_libro-3d-2.webp` (nombre nuevo para que la web lo vuelva a copiar).
- Página de la colección Límite Abisal (Elementor 1071): la imagen 1083 se cambia por la 1666; nada más.
- Las imágenes antiguas (881 y 1083) siguen en la biblioteca, sin uso conocido.
- Al cambiar la portada por la API de WooCommerce, Yoast conserva la imagen antigua para compartir hasta que se vuelve a guardar el producto (`POST /wp/v2/product/<id>`).

### Reedición (28-12-2026, noche)
A petición del responsable («cámbiala ya»), la web enseña la cubierta nueva de la reedición antes de que Amazon la publique: portada 1669 (`portada-el-pueblo-blanco-reedicion.jpg`) en el producto 880 y en la página 1071, libro en 3D `…_libro-3d-3.webp`, páginas interiores 11 y 187, y 198 páginas. Las imágenes 881, 1083 y 1666 quedan en la biblioteca.
