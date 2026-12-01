# Páginas de colección e inicio · revisión del 1-12-2026

Páginas hechas con Elementor (ids 1071, 1094, 1115, 1117 y 7). Los libros están puestos a mano en tarjetas: no se
actualizan solos desde la tienda, y no se pueden editar por API con la clave de WooCommerce. Cada cambio se hace en
Elementor: **Editar con Elementor → clic en el elemento → cambiar texto o enlace → Actualizar**. Para añadir un libro,
lo más rápido es **duplicar** la última tarjeta (clic derecho → Duplicar) y cambiar la imagen, los textos y el enlace.

Revisión automática: `python3.13 scripts/revisar_web.py` (se repite cada semana).

---

## 1. Límite Abisal · https://elgabinetenegro.com/coleccion-limite-abisal/

**Errores**
1. **El mar de las tinieblas**: el botón lleva a *Makt myrkranna* (B0HS1NSY55). Enlace correcto:
   `https://www.amazon.es/dp/B0HR1C3D5S`
2. **Los perros de Tíndalos aparece dos veces** y **falta *En las montañas de la locura*** (la guía de lectura lo
   recomienda). Convertir la segunda tarjeta de Tíndalos en esta:
   - Autor: `H. P. Lovecraft` · Título: `En las montañas de la locura` · Portada: la de la ficha 892
   - Texto: `Una expedición de la Universidad de Miskatonic perfora el hielo de la Antártida y encuentra, tras una cordillera más alta que el Himalaya, las ruinas de algo que llegó a la Tierra mucho antes que nosotros. La novela más ambiciosa de Lovecraft, entre la crónica de exploración y el horror cósmico.`
   - Botón: `https://www.amazon.es/dp/B0HL9F1KY8`
3. **Makt myrkranna**, faltas en el texto («se publico», «islándesa», doble espacio). Texto corregido:
   `En 1900 se publicó en Islandia una versión de Drácula con un prólogo firmado por el propio Bram Stoker. Durante más de un siglo se tuvo por una simple traducción, hasta que alguien la leyó con atención: es otra novela.`
4. **Lo que yace eternamente** dice «Próximamente» y su botón no lleva a ningún sitio. Ya está a la venta:
   - Autor: `H. P. Lovecraft` · Subtítulo: `Lovecraft esencial · Edición especial`
   - Texto: `Los nueve textos de Lovecraft publicados en Límite Abisal, de «Dagón» a La sombra sobre Innsmouth, reunidos en un solo volumen y ordenados según fueron escritos. Con prólogo y un amplio apéndice: cronología, geografía de los Mitos, el Necronomicón y los Grandes Antiguos. También en tapa dura ilustrada.`
   - Botón: `https://www.amazon.es/dp/B0HTBNNZQK` (tapa blanda; la ficha de la web enlaza también la tapa dura, el ebook y el audiolibro)
5. **Tarjeta «¿ ? Estamos en ello…»**: su botón «Comprar en Amazon» no lleva a ningún sitio. Quitar el botón (la tarjeta puede quedarse).

**Mejoras**
6. **El que susurra en la oscuridad**: autor «H.P. Lovecraft» → `H. P. Lovecraft`. El texto actual es una frase cortada («Una lectura esencial | para quienes buscan…»). Propuesta:
   `En las montañas aisladas de Vermont circulan noticias de sucesos que nadie sabe explicar. Cartas, testimonios y una grabación convierten una disputa entre superstición y razón en una investigación que conduce a una verdad más inquietante que cualquier leyenda.`
7. Franja de autores bajo la cabecera: `Machen · Blackwood · Lovecraft · Chambers · Poe · Kipling · Hodgson · Smith · Long · Renard · Stoker`
8. Guía de lectura, paso 02, añadir al final: `Y si prefieres el recorrido completo, Lo que yace eternamente reúne en un solo volumen los nueve textos de Lovecraft de la colección.`
9. Kipling, Chambers y Poe usan enlaces acortados `amzn.to`: funcionan, pero conviene sustituirlos por `amazon.es/dp/ASIN` (en la tienda esas tres fichas tampoco tienen enlace de compra; si me pasas sus ASIN, arreglo las fichas y te paso los enlaces).

## 2. Cámara Sellada · https://elgabinetenegro.com/coleccion-camara-sellada/

1. **Noche de difuntos** dice «Próximamente» y su botón no lleva a ningún sitio. Ya está a la venta:
   - Autor: `Varios autores` · Subtítulo: `Antología esencial del relato gótico y de fantasmas · Edición especial`
   - Texto: `Dieciséis relatos y una novela breve, de 1816 a 1893: de Hoffmann a Bierce, de las leyendas de Bécquer a Carmilla, «El Horla» y «El papel amarillo». El gran siglo del terror gótico y de fantasmas en un solo volumen, con prólogo y apéndice.`
   - Botón: `https://www.amazon.es/dp/B0HTC54NYS`
2. Franja de autores: `Le Fanu · Henry James · Maupassant · Stevenson · Bécquer · Pardo Bazán · Bierce · y otras voces de lo inquietante`
3. Guía de lectura, en el párrafo de introducción, añadir: `Si quieres recorrerla de una vez, Noche de difuntos reúne diecisiete puertas de la colección en un solo volumen.`

El resto de botones de esta página son correctos.

## 3. Archivo Arcano · https://elgabinetenegro.com/coleccion-archivo-arcano/

1. **Drácula: Los manuscritos perdidos**: el botón dice «Tapa dura» pero lleva al **ebook** (B0HQZXC71F). Enlace correcto:
   `https://www.amazon.es/dp/B0HQJNHR8H`
2. **Falta el volumen V**. Duplicar la tarjeta de Drácula y poner:
   - Cabecera: `VOLUMEN V · ARCHIVO ARCANO`
   - Título: `El libro de los licántropos`
   - Autores: `Petronio · Marie de France · Marryat · Bierce · Saki · y otros siete autores`
   - Texto: `Antes de la luna llena y de la bala de plata, el hombre lobo era el vecino, el marido, la esposa. Trece textos, de la Roma de Nerón a la Inglaterra eduardiana, reúnen la gran tradición literaria del licántropo: leyendas medievales, actas reales de los procesos de licantropía, cuentos góticos victorianos y relatos de Marryat, Bierce y Saki.`
   - Rasgos: `Tapa dura · 13 textos · 13 láminas` / `Prólogo · Apéndice sobre el mito y los procesos`
   - Botón «Comprar en Amazon · Tapa dura»: `https://www.amazon.es/dp/B0HTFB3YCF`
   - Portada: la de la ficha 1349.
3. Textos que cuentan los volúmenes:
   - «Cuatro piezas de colección, cuatro formas de acercarse a lo inquietante.» → `Cinco piezas de colección, cinco formas de acercarse a lo inquietante.`
   - Guía: «Cuatro expedientes. Tú eliges el primero.» → `Cinco expedientes. Tú eliges el primero.`

## 4. Archivo Lupin · https://elgabinetenegro.com/archivo-lupin/

1. **Falta 813 (volumen IV)**. Duplicar la tarjeta de *La Aguja Hueca* y poner:
   - Cabecera: `VOLUMEN IV · MAURICE LEBLANC` · Título: `813` · Línea: `El Archivo Lupin · Nº 4`
   - Texto: `París, Palace Hotel. El millonario Rodolfo Kesselbach aparece asesinado en su suite y, en su agenda, hay una cifra que nadie sabe descifrar: 813. Lupin solo había ido a robarle; ahora es el principal sospechoso. Esta edición incluye prólogo literario y apéndice contextual.`
   - Botón: `https://www.amazon.es/dp/B0HSP9CJNB` · Portada: la de la ficha 1303.
2. «Tres aventuras. Un mismo ingenio.» → `Cuatro aventuras. Un mismo ingenio.`
3. Orden de lectura, el párrafo: «…después *Contra Herlock Sholmès* y, por último, *La Aguja Hueca*.» →
   `…después Contra Herlock Sholmès, La Aguja Hueca y, por último, 813.`
   Y un paso nuevo, duplicando el 03:
   - `04` · `813` · `Volumen IV. Un crimen en un hotel de París, una cifra indescifrable y un adversario que va siempre un paso por delante: la aventura más sombría del caballero ladrón.`
4. **La Aguja Hueca**: el botón usa un enlace acortado (`link.amazon/…`). Enlace directo, el mismo de la ficha 1040: `https://www.amazon.es/dp/B0HNPL2Q14`
5. *Contra Herlock Sholmès* enlaza a B0HN2PTQ1T, que no figura en la ficha de la tienda (905, sin botón de compra principal). Comprobar que es la tapa blanda.

## 5. Inicio · https://elgabinetenegro.com/

1. **No hay ninguna novedad en portada.** Propuesta: duplicar el bloque «UNA SELECCIÓN DEL GABINETE» y colocarlo justo encima:
   - Rótulo: `RECIÉN LLEGADOS AL GABINETE` · Título: `Las últimas piezas.` · Entradilla: `Lo más reciente de cada sala. Para leer en invierno o para regalar.`
   - Tarjetas (los botones, mejor a la ficha de la web, que ofrece todos los formatos):
     - `LÍMITE ABISAL · EDICIÓN ESPECIAL` · `Lo que yace eternamente` · `Los Mitos de Cthulhu en un solo volumen: nueve relatos y novelas esenciales de Lovecraft.` → https://elgabinetenegro.com/tienda/lo-que-yace-eternamente/
     - `CÁMARA SELLADA · EDICIÓN ESPECIAL` · `Noche de difuntos` · `Diecisiete puertas cerradas: el gran siglo del relato gótico y de fantasmas.` → https://elgabinetenegro.com/tienda/noche-de-difuntos/
     - `ARCHIVO ARCANO · VOLUMEN V` · `El libro de los licántropos` · `Trece historias de hombres lobo, de Petronio a Saki, en tapa dura y con láminas.` → https://elgabinetenegro.com/tienda/el-libro-de-los-licantropos/
     - `ARCHIVO LUPIN · Nº 4` · `813` · `Un magnate asesinado, una cifra indescifrable y la aventura más sombría de Lupin.` → https://elgabinetenegro.com/tienda/813-el-archivo-lupin-no-4/
2. Banda de Archivo Arcano: «*El libro de las casas encantadas* y *El libro de los cultos prohibidos*: dos expedientes independientes, dos formas de acercarse a lo inquietante.» →
   `Cinco expedientes independientes, de las casas encantadas a los hombres lobo: cinco formas de acercarse a lo inquietante.`
3. Los botones de «Una selección del Gabinete» son correctos.

---
## Comprobación (1-12-2026, después de los cambios del responsable)
Aplicado todo, verificado en la web con `scripts/revisar_web.py` y búsqueda de textos. Queda:
- Límite Abisal, tarjeta de *El que susurra en la oscuridad*: el autor sigue como «H.P. Lovecraft» (falta el espacio: `H. P. Lovecraft`).
- Pendiente sin urgencia: enlaces `amzn.to` de Kipling, Chambers y Poe, y comprobar que B0HN2PTQ1T (*Contra Herlock Sholmès*) es la tapa blanda.
