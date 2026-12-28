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
