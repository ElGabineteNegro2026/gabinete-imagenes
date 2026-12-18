<?php
/**
 * Gabinete · fecha en español en entradas y archivos («1 de diciembre de 2026»).
 * El tema Author Writer escribe la fecha con un formato fijo en inglés (F j, Y) e ignora Ajustes → Generales.
 * Code Snippets → Añadir nuevo → pegar SIN la línea «<?php» → «Ejecutar en todas partes» → Guardar y activar.
 */
add_filter( 'get_the_date', function ( $fecha, $formato, $post ) {
	if ( is_admin() || ! $formato || false === strpos( $formato, 'F' ) || false !== strpos( $formato, '\d\e' ) ) {
		return $fecha;
	}
	return get_post_time( 'j \d\e F \d\e Y', false, $post, true );
}, 10, 3 );
