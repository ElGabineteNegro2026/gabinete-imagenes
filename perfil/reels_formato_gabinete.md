# Cómo presentamos los libros en los reels · formato del Gabinete (8-12-2026)

Encargo del responsable (8-12): investigar qué reels de libros funcionan en Instagram y crear nuestra propia forma de presentar los libros. Código: `scripts/reels_v2.py` (función `cierre_gabinete`, `libro_3d`, `sello_lacre`). Prueba del formato: `publicaciones/2026-12-14_semana/2026-12-14_reel_lovecraft.mp4` («La primera línea», Lo que yace eternamente).

## 1. Lo que dice la investigación
Fuentes: guías de BookBub, Arcadia Publishing, Later, Buffer, SocialPilot y blogs de bookstagram de 2026 (enlaces al final). Casi todas son guías de marketing, no datos de Meta, así que los porcentajes concretos no se toman en serio. Las conclusiones en las que coinciden:

1. **Lo que pesa en el algoritmo** (según Adam Mosseri, jefe de Instagram, recogido por Later, Buffer y SocialPilot): **tiempo de visionado**, **envíos por alcance** (que se mande por mensaje privado) y **me gusta por alcance**. Los envíos son lo que lleva el reel a quien no nos sigue.
2. **Los dos o tres primeros segundos deciden.** Si se van al principio, el reel deja de enseñarse. Hace falta un gancho claro desde el primer fotograma.
3. **Corto y que se pueda volver a ver:** de 15 a 20 segundos (BookBub). Un reel corto que se ve entero, o dos veces, rinde más que uno largo a medias.
4. **Sin sonido:** la mayoría ve los reels en silencio, así que la historia tiene que estar en el texto de la pantalla (Arcadia).
5. **No vender de entrada:** el «compra mi libro» funciona mal. El título y la portada, al final, cuando el espectador ya está dentro (Pexo).
6. **Formatos de bookstagram que funcionan:** la **primera línea** (la frase de arranque y luego la portada), el **POV** («POV: …» más la premisa y la portada), la **lista de ingredientes** (tres elementos que aparecen uno a uno), el **«si te gustó X»** (con detalles concretos, no genérico) y los formatos de **elegir o votar**, que dan comentarios.
7. **Originalidad:** Instagram favorece el contenido original frente al reciclado. Nuestros grabados, láminas y portadas son material propio que nadie más tiene.
8. **Pocos hashtags:** de 3 a 5 son suficientes. Nosotros ya usamos 5.

Nuestros datos van en la misma línea (Panel profesional, 8-12): los 3 contenidos más vistos del mes son reels (75, 54 y 37 visualizaciones) y los 2 con más interacciones también.

## 2. Nuestra forma: «Piezas rescatadas»
Todos los reels tienen la misma estructura y la misma firma, para que se reconozcan sin ver el nombre de la cuenta.

| Tramo | Qué pasa | Reglas |
|---|---|---|
| 0-2 s · **Gancho** | Imagen en movimiento y texto **ya en pantalla en el fotograma 0** | Frase de 4-8 palabras. Nunca un fundido desde negro ni el logotipo. |
| 2-11 s · **Expediente** | 2-3 escenas sobre grabados o láminas **del propio libro**, con la cámara siempre en movimiento | Una idea por pantalla. El texto entra línea a línea y se lee sin sonido. Nada de precios ni «compra». |
| 11-17 s · **La pieza** | Cierre común (`cierre_gabinete`): el **libro en 3D gira** enseñando el lomo y se queda de frente, y cae el **sello de lacre** con el monograma | Título arriba, colección y formato abajo, «Enlace en la bio». El sello es nuestra firma: «No publicamos libros. Rescatamos piezas». |

**Firma sonora:** fondo grave y viento, un golpe grave en cada corte y un golpe seco al caer el sello. Todo generado aquí, sin música de terceros.

**Firma visual:** marco de doble filete, duotono sepia y verde botella, grano de película y polvo en suspensión.

## 3. Las cinco series (rotarlas; 2 reels por semana)
1. **La primera línea:** la frase con la que empieza el libro o uno de sus relatos, sacada **de nuestra traducción** (repositorio editorial, carpeta `texto/`), y luego quién la escribió y la pieza. Funciona con los clásicos con arranques famosos. Ejemplo: Lovecraft, «La llamada de Cthulhu».
2. **Expediente real:** un hecho histórico verificado (Burdeos, 1603; Allariz, 1853), su grabado de la época y la pieza. Es el reel de Licántropos que gustó.
3. **Tres ingredientes:** tres elementos de la historia que aparecen uno a uno («Una institutriz. Dos niños. Una casa que no está vacía.») y la pieza. Es la lista de ingredientes en nuestra voz.
4. **Si te gustó…:** una película, serie o libro conocido y su origen en nuestro catálogo, con un detalle concreto compartido, nunca genérico. Cada comparación se verifica antes.
5. **¿Cuál abrirías?:** de 2 a 4 piezas con su lomo en 3D y una sola pregunta («¿Casas, cultos, objetos o Drácula?»). Busca comentarios.

## 4. Texto del reel en Instagram (para pedir envíos)
- **Primera línea del texto:** la misma frase del gancho, porque se lee bajo el vídeo.
- **Cierre:** una invitación a mandarlo, además de la pregunta. Por ejemplo: «Mándaselo a quien todavía cree que el hombre lobo nace con la luna llena».
- 5 hashtags, como hasta ahora.
- **Portada del reel:** el fotograma del libro de frente con el sello (`*.portada.jpg`), para que la cuadrícula del perfil quede uniforme.

## 5. Lista de comprobación antes de programar
- [ ] ¿Se entiende el gancho con el sonido apagado y en el primer fotograma?
- [ ] ¿Cada pantalla tiene una sola idea y aguanta en pantalla lo bastante para leerla?
- [ ] ¿Hay algún fotograma vacío o negro? No debería haber ninguno.
- [ ] ¿Las imágenes de fondo son láminas o grabados del libro, o de dominio público con su crédito?
- [ ] ¿Los datos y las citas están verificados (y las citas salen de nuestra traducción)?
- [ ] ¿Dura entre 15 y 20 s y el .mp4 pesa menos de 30 MB?
- [ ] ¿La portada se ve entera en la cuadrícula del perfil? Recorta a 3:4: título, libro y llamada, entre y=240 e y=1680.
- [ ] ¿He revisado los fotogramas (gancho, escena central, giro del libro, sello)?

## 6. El libro en 3D
- Las caras salen de la **cubierta completa de la tapa dura** (repositorio editorial, `proyectos/<libro>/cubierta/*_cubierta_tapa_dura.jpg`): se recortan el frente y el lomo y se guardan en `recursos/3d/<libro>_frente.jpg` y `_lomo.jpg`. Si el libro no tiene tapa dura, sirve la portada del ebook como frente y un lomo liso.
- `libro_3d(frente, lomo, ángulo)` lo dibuja con perspectiva real, luz según el giro, brillo que barre la tapa, canto de páginas y sombra. Va dentro del vídeo y no hay que hacer nada a mano.
- Para una imagen fija, un mockup a mano en https://diybookcovers.com/3Dmockups/ (enlace del responsable) es una alternativa. Para los reels usamos el nuestro, que anima el giro.

## Fuentes
- BookBub, «How to use short-form video to market your book»: https://insights.bookbub.com/how-to-use-short-form-video-market-your-book/
- Arcadia Publishing, «How to hook readers in seconds»: https://www.arcadiapublishing.com/blogs/author-blog/how-to-hook-readers-in-seconds-3-video-hooks-authors-can-use-this-week
- Later, «Instagram Reels algorithm»: https://later.com/blog/instagram-reels-algorithm/
- Buffer, «How the Instagram algorithm works (2026)»: https://buffer.com/resources//instagram-algorithms/
- SocialPilot, «Instagram Reels algorithm 2026»: https://www.socialpilot.co/es/blog/instagram-reels-algorithm
- Pexo, «Book trailers for Instagram Reels»: https://pexo.ai/blog/book-trailer-instagram-reels-8705
- Self Pub Hub, «Instagram Reels ideas for writers»: https://selfpubhub.us.com/instagram-reels-ideas-authors
- Bookishelf, «Bookstagram for authors 2026»: https://www.bookishelf.com/bookstagram-for-authors/
- Vuga Publishing, «Bookstagram strategy 2026»: https://vugapublishing.com/blog/45-bookstagram-strategy-2026
