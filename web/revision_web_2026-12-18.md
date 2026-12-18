# Revisión general de la web · 18-12-2026

Revisión hecha por el Responsable Social Media y contenidos web, solo de lectura: 14 páginas, 9 entradas y 60 productos de la API,
recorrido con navegador en escritorio y móvil (iPhone 13), 112 enlaces internos y 63 externos. **No se ha cambiado nada.**

## A. Errores (corregir ya)
| # | Dónde | Qué pasa | Arreglo |
|---|---|---|---|
| A1 | Inicio · «Las últimas piezas» | La portada de *El libro de los licántropos* da **404** (imagen rota, se ve el texto alternativo). | Volver a enlazar la portada actual de la biblioteca de medios. |
| A2 | Inicio · «Las últimas piezas» | **Las portadas enlazan a otro libro que su botón**: Lo que yace → Cultos prohibidos; Noche de difuntos → Caballero ladrón; Licántropos → El gran dios Pan; 813 → Los muertos y los invisibles. | Poner a cada imagen el mismo enlace que su botón. |
| A3 | Pie de todas las páginas | El logotipo enlaza a **wpmet.com/plugin/elementskit/photography** (resto de la plantilla). | Enlazar a la portada. |
| A4 | Web entera | **Faltan las páginas legales**: no hay aviso legal con los datos del titular (LSSI), ni política de privacidad (RGPD), ni política de cookies ni aviso de cookies. «Términos y condiciones» no identifica al titular. Es imprescindible antes de recoger correos (lista de espera de Carmilla). | Crear Aviso legal, Política de privacidad y Política de cookies, y enlazarlas en el pie. Hacen falta los datos del titular (nombre o razón social, NIF, domicilio, correo). |
| A5 | Fichas 50 y 54 | Precios desactualizados: *Carmilla* 8,99 € (ahora **10,95 €**, reedición del 17-12) y *El gran dios Pan* 7,99 € (ahora **10,49 €**, DC-16). | Actualizar precio y botón (y portada nueva de Carmilla). |
| A6 | Archivo Arcano (1115) | Dice «Cinco expedientes» y «Cinco piezas», pero hay seis volúmenes y falta **La guerra de los mundos (VII)**. La tarjeta de Momias dice «10 textos»; la ficha, **doce**. | Corregir textos, añadir la tarjeta del vol. VII. |
| A7 | Inicio · bloque Archivo Arcano | «Cinco expedientes independientes, de las casas encantadas a los hombres lobo»: ya son siete. | «Siete expedientes, de las casas encantadas a la invasión marciana». |
| A8 | Producto 624 (curso) | Producto de compra directa a 29 € con la descripción vacía y sin condiciones de venta. | Despublicarlo o completarlo (y entonces hacen falta condiciones de venta y desistimiento). |
| A9 | Entradas 1293 y 1308 | Dos comentarios del mismo día y autor, genéricos, con enlace a un blog de decoración: **spam de enlaces**. | Marcar como spam y activar la moderación (o Akismet). |
| A10 | Página 404 | En inglés: «Oops! Page Not Found». | Traducir y añadir un buscador y enlaces a las colecciones. |

## B. SEO
- **Sin meta descripción**: las 4 colecciones, Podcast, Los archivos del Gabinete, Términos y fichas antiguas (Carmilla, Otra vuelta de tuerca, El gran dios Pan, Jekyll y Hyde). Propuestas en el apartado E.
- **Sin H1**: Librería, Los archivos del Gabinete y Términos.
- **Texto alternativo**: 47 de 50 fichas publicadas tienen la portada sin `alt`, y hay 4-8 imágenes sin `alt` en cada colección y en el inicio. Propuesta: rellenarlo por API con «Portada de *Título*, de *Autor* (Colección)».
- Tres enlaces `amzn.to` en Límite Abisal (Kipling, Chambers, Poe) y uno `link.amazon` en la Aguja Hueca: mejor `amazon.es/dp/ASIN`.
- Títulos SEO genéricos («Colección Límite Abisal - El Gabinete Negro»): añadir el género, p. ej. «Límite Abisal: horror cósmico y ficción extraña | El Gabinete Negro».

## C. Rendimiento
- Inicio: 3,4 MB y 5,4 s en escritorio. **Podcast: 7,9 MB** (reproductores de iVoox incrustados). Colecciones: 3,2-3,6 MB.
- Propuesta: convertir portadas a WebP (o activar la conversión de LiteSpeed/Hostinger), cargar los reproductores de iVoox solo al pulsar («fachada»), y revisar las imágenes de cabecera de más de 300 KB.

## D. Mejoras de contenido y diseño
1. **«Las últimas piezas»** del inicio está atrasada: faltan *El libro de las momias*, *El huésped de Drácula*, *La guerra de los mundos* y *Makt myrkranna*. Propuesta: Momias, Guerra de los mundos, Huésped y Lo que yace eternamente.
2. **Captar correos**: no hay ningún formulario en la web. Una sola lista («Cartas del Gabinete»: novedades y preventas) serviría para Carmilla y para los lanzamientos.
3. **«Explorar los audiolibros»** lleva a la librería general: mejor a un filtro o sección de audiolibros.
4. Pie: «No publicamos libros. Rescatamos piezas.» aparece dos veces seguidas (manifiesto y pie); «Terminos» sin tilde; el enlace «Libros» del pie podría ser «Librería».
5. En las fichas de Licántropos y Momias (Archivo Arcano), las líneas técnicas van en tipografía monoespaciada, distinta de los volúmenes I-IV.
6. Botón «ver libro» en minúscula (Noche de difuntos) frente a «Ver libro» en el resto.

## E. Meta descripciones propuestas
- **Límite Abisal**: «Horror cósmico y ficción extraña: Lovecraft, Machen, Blackwood, Hodgson y Renard en ediciones cuidadas. La colección de lo inexplicable de El Gabinete Negro.»
- **Cámara Sellada**: «Misterio clásico, fantasmas y terror gótico: Le Fanu, Bécquer, Stoker, Wilde, Hoffmann. Relatos que susurran, en la colección Cámara Sellada.»
- **Archivo Arcano**: «Antologías ilustradas en tapa dura: casas encantadas, cultos, objetos malditos, Drácula, licántropos, momias y La guerra de los mundos. Piezas para conservar.»
- **Archivo Lupin**: «Las aventuras de Arsène Lupin, de Maurice Leblanc, en orden y en traducción cuidada: del caballero ladrón a 813. El Archivo Lupin.»
- **Podcast**: «Archivos Prohibidos, el podcast de El Gabinete Negro: hombres lobo reales, libros malditos y los clásicos del terror, contados en voz baja.»
- **Los archivos del Gabinete**: «Artículos sobre los clásicos del terror y el misterio: Makt myrkranna, Machen, Bierce, Lupin, El Rey de Amarillo y más.»

## F. Carmilla · Bibliotheca Arcana (página 1404, borrador)
Problemas del borrador:
1. **El botón «Lista de espera» no lleva a ningún sitio** (id `#lista-espera` mal escrito, sin enlace) y **no hay formulario** en la página.
2. El acordeón tiene los títulos de ejemplo («Elemento del acordeón 1 y 2») y el segundo está vacío.
3. Texto repetido: el contenido del estuche aparece dos veces casi igual.
4. «Libro distinto de la edición **KDP**»: jerga interna; mejor «de la edición de Amazon».
5. No menciona la **edición ilustrada de Amazon (59,95 €, aprobado el 18-12)**, que es la que comprará la mayoría.
6. Una sola imagen, el libro sobre fondo blanco, sin texto alternativo; hay doce imágenes de promoción mejores.
7. Sin slug, sin título ni meta descripción de Yoast.
8. El contenido del estuche no coincide con la ficha del Editor Jefe: la página cita ficha de identidad, informe y certificado; la ficha, la **carta del general Spielsdorf lacrada** y el **amuleto contra el upiro**. Hay que fijar la lista.
9. Recoger correos sin política de privacidad ni casilla de consentimiento incumple el RGPD (ver A4).

Propuesta de diseño: `web/propuestas/carmilla_2026-12-18/` (maqueta `index.html` y capturas en escritorio y móvil). Estructura:
hero con el libro y doble llamada · gancho («se parece demasiado a un retrato pintado en 1698») · **dos ediciones lado a lado**
(ilustrada en Amazon, 59,95 €; de coleccionista numerada, 50 ejemplares, 79 € provisional) · la obra (los cuatro casos de Hesselius)
· el interior (doble página y portadilla) · el Archivo Hesselius (cuatro documentos) · **lista de espera con formulario y RGPD** ·
preguntas frecuentes · cierre con el lema. Slug propuesto: `carmilla-bibliotheca-arcana`.
Meta descripción: «Carmilla y los casos del doctor Hesselius, de Le Fanu, en edición ilustrada a color y en edición de coleccionista numerada (50 ejemplares). Bibliotheca Arcana I.»

---

## Arreglos aplicados el 18-12-2026 (autorizados por el responsable)
Copias del estado anterior en `web/copias/*_2026-12-18_antes.json` (diseños de Elementor y productos) y del posterior en `*_despues.json`.

- **A1-A2 · Inicio, «Las últimas piezas»** (una por colección): Lo que yace eternamente · **El huésped de Drácula** (sustituye a Noche de difuntos) · **La guerra de los mundos** (sustituye a Licántropos, cuya portada daba 404) · 813. Cada portada enlaza ya a su propia ficha; «ver libro» → «Ver libro».
- **A3 · Pie**: el logotipo enlaza a la portada (antes, a wpmet.com).
- **A5 · Precios**: Carmilla 10,95 € (y portada nueva de la reedición); El gran dios Pan 10,49 €. **Además**: el botón de tapa blanda de El gran dios Pan llevaba al ebook (B0GT54Z1HR); ahora va a la tapa blanda **B0GT8FCXKD**, en la ficha, en Límite Abisal y en el inicio.
- **A6 · Archivo Arcano**: «Siete expedientes», «Siete piezas de colección», Momias «12 textos» y su portada enlazada a la ficha; tarjeta nueva del **vol. VII, La guerra de los mundos**.
- **A7 · Inicio**: «Siete expedientes independientes, de las casas encantadas a la invasión marciana».
- **Enlaces de portadas equivocados en las colecciones** (mismo fallo que en el inicio): Límite Abisal 6 (cinco portadas llevaban a En las montañas de la locura, y la de Montañas a Los perros de Tíndalos), Cámara Sellada 2 (La resucitada y Belfegor llevaban a Los muertos y los invisibles), Archivo Lupin 1 (813 llevaba a La Aguja Hueca).
- **Fichas que faltaban**: El huésped de Drácula, añadido a la página de Cámara Sellada (`revisar_web.py` ya no da avisos de libros que falten).
- **Meta descripciones**: Cámara Sellada, Límite Abisal, Archivo Arcano, Archivo Lupin, Podcast, Los archivos del Gabinete, Términos; fichas de Carmilla, Otra vuelta de tuerca, El gran dios Pan y Jekyll y Hyde.
- **Textos alternativos**: 103 imágenes de la biblioteca de medios (portadas de todas las fichas y de las páginas de colección e inicio). Lista en `web/copias/alt_texts_2026-12-18.json`.
- **Página 404**: creada la página 1444 «Página no encontrada» (https://elgabinetenegro.com/pagina-no-encontrada/), con el diseño de la web y enlaces a la librería, el inicio y las cuatro colecciones. Para que sustituya a la 404 del tema hace falta activar `web/snippets/gabinete-404.php` en Code Snippets (requiere administrador). El mismo fragmento la deja en noindex.

Pendiente: aviso legal, privacidad y cookies (A4, faltan los datos del titular); curso 624 (A8); comentarios de spam (A9, requieren permiso de moderación); enlaces amzn.to; página de Carmilla (decisiones pendientes).

## Portadas nuevas (18-12-2026, cubiertas del responsable)
- **El gran dios Pan** (54): portada nueva en la ficha (media 1446), en el inicio (2 imágenes) y en Límite Abisal (2).
- **El libro de los objetos malditos** (1277): portada nueva en la ficha (media 1449) y en Archivo Arcano; quitada de la galería la cubierta completa antigua de KDP (media 1279, que mostraba el diseño anterior). Se conservan las dos ilustraciones interiores.
- Caras para el libro en 3D en `recursos/3d/` (frente y lomo de las dos). Copias previas en `web/copias/*_portada_antes.json`.
- La imagen para redes de Yoast (og:image) de esas páginas sigue mostrando la portada antigua hasta que Yoast refresque su caché.

## Páginas legales, pie y Carmilla (18-12-2026, tarde; decisiones del responsable)
- **Publicadas** (Elementor, estilos en línea): Aviso legal (1451, /aviso-legal/), Política de privacidad (1452), Política de cookies (1453) y Condiciones de venta y devoluciones (1454, /condiciones-de-venta/). Fuente: `web/legal/*.md`. Sin titular ni NIF por decisión del responsable (la LSSI los exige; avisado). Envíos: Correos, «Servicio Especial de Paquetería», entrega a domicilio, toda España.
- **Pie** (789): Inicio · Librería · Podcast · Aviso legal · Privacidad · Cookies · Condiciones de venta. La página «Términos y condiciones» (385) queda sin enlazar: su contenido está ya en el aviso legal.
- **CookieYes** instalado por el responsable: el aviso sale, pero en inglés, con el azul por defecto y **sin bloquear** iVoox (Google Analytics, Triton) ni las cookies `sbjs_*` antes del consentimiento. Hay que configurarlo (ver informe).
- **Carmilla** (1404): montada en Elementor con la maqueta v2, **en borrador**, slug `carmilla-bibliotheca-arcana`, meta descripción de Yoast. Imágenes nuevas en la biblioteca: 1459-1462. El formulario está como `[sibwp_form id=1]`, que **todavía no se muestra**: falta crear el formulario en el plugin de Brevo.

## Podcast: reproductor de iVoox (18-12-2026)
- Encargo: que el reproductor no cargue cookies de terceros antes de aceptar. Mi usuario no puede guardar `<iframe>` ni `onclick` (WordPress los filtra al mostrar la página), y al guardar la página **se dejó de ver el reproductor incrustado**, también al restaurar el original.
- Solución puesta: bloque «Archivos Prohibidos · Escuchar en iVoox» con enlace (sin cookies de iVoox, comprobado), y textos de alrededor ajustados.
- Para volver a tener el reproductor dentro de la página, cargándose solo al pulsar: pegar `web/snippets/podcast-reproductor-ivoox.html` en ese widget HTML con un usuario administrador (comprobado en navegador: cerrado, 0 peticiones a iVoox).
- **Regla**: no editar con mi usuario páginas que tengan widgets HTML con iframes o scripts (antes, revisar con `grep`).

## Cookies: comprobación final (18-12-2026)
Complianz configurado por el responsable. Antes de aceptar: solo `__cf_bm` y las de Stripe (técnicas); nada de iVoox, Google Analytics ni Triton. El reproductor de iVoox (restaurado en Podcast) sale bloqueado con marcador y se carga al aceptar. El aviso enlaza a cookies, privacidad y aviso legal. Atribución de pedidos de WooCommerce desactivada.
