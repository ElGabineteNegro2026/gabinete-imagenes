# Episodio VI · Hombres lobo: los procesos reales · notas de producción

## Calendario propuesto
- **El libro tiene que estar a la venta antes de publicar el episodio.** Según `gabinete-editorial/proyectos/el-libro-de-los-licantropos/estado.md`, el envío a KDP es la semana del 6 al 12-12-2026.
- Publicación en iVoox: **jueves 17-12-2026**. Da tiempo a que llegue el pedido para Reyes y a hacer la promoción del 17 al 20.

## ElevenLabs
- Voces del podcast (indicadas por el responsable el 1-12-2026):
  - **Beatriz** (`gJlzF5JxsCvM5hQAoRyD`): presenta, conduce y despide.
  - **Salva** (`hyKxCTlAqtnW188CgltM`): narración.
  - **DOCUMENTO** (citas de las actas): tercera voz por elegir en la biblioteca de ElevenLabs (autorizado el 1-12); criterio en `guion.md`.
- Modelo multilingüe; estabilidad media-alta para el narrador (unos 0,5) y algo más alta para DOCUMENTO.
- Pronunciación (si falla, añadir alias en un diccionario de pronunciación):
  - Grenier → «grenié»
  - Saint-Antoine-de-Pizon → «santantuán de pisón»
  - Duthillaire → «dutiyér»
  - Forêt → «foré»
  - Pierre de Lancre → «pier de lancr»
  - Dôle → «dol»
  - Bedburg → «bédburg»
  - Baring-Gould → «béring gúld»
  - Marie de France → «marí de frans»
  - Bisclavret → «bisclavré»
  - *lobishome* → «lobisóme»
  - Allariz → «allaríz»
- Sintonía y cortinillas: las de los episodios anteriores (no hay música de terceros nueva).

## Descripción para iVoox
> En 1603, un pastor de trece años de las Landas les dice a unas muchachas que es hombre lobo. Afirma que un «Señor del Bosque» le dio una piel y un ungüento. El caso llega al Parlamento de Burdeos, que en lugar de mandarlo a la hoguera lo encierra en un convento. En este episodio abrimos los expedientes reales de licantropía: Jean Grenier, los procesos del Franco Condado y, en España, el caso de Manuel Blanco Romasanta.
>
> El expediente completo está en «El libro de los licántropos. Historias de hombres lobo, de Petronio a Saki» (Archivo Arcano V, tapa dura): https://elgabinetenegro.com/tienda/el-libro-de-los-licantropos/

## Promoción en Instagram (pendiente de aprobación)
- Jue 17 · Imagen del episodio: «El muchacho que decía ser lobo. Burdeos, 1603». Lleva la portada del libro y el logotipo del podcast.
- Vie 18 · Reel de 15-20 s: la frase «Ya te cogeré luego» sobre negro, las dunas y los pinos en sepia, la portada al final (`scripts/reels.py`). Si conviene, un fragmento del audio de ElevenLabs en lugar del drone.
- Historia con enlace a iVoox, con un sondeo: «¿Monstruo, loco o niño abandonado?».

## Comprobaciones de datos
- Wikipedia (inglés, «Werewolf»): «In 1603, a teenage werewolf was sentenced to life imprisonment in Bordeaux»; Garnier, Dôle, 1573; Stumpp, Bedburg, ejecutado en 1589; Romasanta juzgado en 1853 en Galicia como *lobishome*.
- Wikipedia (español, «Manuel Blanco Romasanta»): trece asesinatos confesados y nueve probados; juicio en Allariz y sentencia del 6-4-1853; pena de muerte conmutada por Isabel II tras la carta de un hipnólogo francés; muerte en la prisión de Ceuta en 1863.
- El resto sale del capítulo VII de Baring-Gould (en el libro) y de su apéndice (visita de De Lancre en 1610, recogida en su *Tableau de l'inconstance…*, 1612).
- **Discrepancia interna del libro:** Baring-Gould atribuye el discurso al «primer presidente» del Parlamento; el apéndice, al «fiscal». El guion no lo atribuye a nadie («en la sala se dice…»). Convendría unificarlo en el libro.

## Locución generada (1-12-2026)
- Flujo de ElevenLabs: «Archivos Prohibidos VI · Hombres lobo» (https://elevenlabs.io/app/flows/LNRXMujOPK9mXLiu3kEN). Un nodo por segmento (25) y, al final, el montaje **`archivos-prohibidos-06_hombres-lobo_voz.mp3`** (nodo `MI0qn6a9lcq8K7lu7a00`): 13 min 39 s, mono, 128 kbps, −16,6 LUFS integrados.
- Modelo `eleven_multilingual_v2`, una toma por segmento, ajustes de voz por defecto. Coste: unos 11 700 créditos (plan Starter, 30 231 al mes).
- DOCUMENTO: **Spanish Narrator – Warm, Mature & Trustworthy** (`dabBScGPxrhZRE621vIm`), masculina, madura, castellana.
- Montaje: segmentos en orden con 0,35 s de silencio entre ellos (las pausas `<break>` del guion van dentro de cada segmento) y normalización a −16 LUFS / −1,5 dBTP. **Sin sintonía ni cortinillas**: hay que añadirlas en la edición final.
- Los alias de pronunciación de arriba se aplicaron directamente al texto enviado (Grenié, Dutiyér, Foré, Santantuán de Pisón, Pier de Lancr, Béring Gúld, Marí de Frans, Bisclavré, lobisóme, Allaríz, Dol). `locucion.json` conserva la grafía correcta. En el cierre, «@elgabinetenegro» se locutó como «arroba el gabinete negro».
- Pendiente: escucharlo entero (sobre todo nombres franceses y el paso entre voces) y regenerar el segmento que falle; cada nodo se puede repetir solo.
