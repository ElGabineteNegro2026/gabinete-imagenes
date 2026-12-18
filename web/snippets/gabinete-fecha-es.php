<?php
/**
 * Gabinete · fecha en español en entradas y archivos («1 de diciembre de 2026»).
 * El tema Author Writer escribe la fecha con un formato fijo en inglés (F j, Y) e ignora Ajustes → Generales.
 * Cubre get_the_date (listados) y get_the_time (cabecera de cada entrada).
 * Code Snippets → pegar SIN la línea «<?php» → «Ejecutar en todas partes» → Guardar y activar.
 */
function gabinete_fecha_es( $fecha, $formato, $post ) {
	if ( is_admin() || ! is_string( $formato ) || '' === $formato || false === strpos( $formato, 'F' ) || false !== strpos( $formato, '\d\e' ) ) {
		return $fecha;
	}
	return get_post_time( 'j \d\e F \d\e Y', false, $post, true );
}
add_filter( 'get_the_date', 'gabinete_fecha_es', 10, 3 );
add_filter( 'get_the_time', 'gabinete_fecha_es', 10, 3 );

// «By » del tema → «Por ».
add_filter( 'gettext', function ( $traduccion, $texto, $dominio ) {
	return ( 'author-writer-wda' === $dominio && 'By ' === $texto ) ? 'Por ' : $traduccion;
}, 10, 3 );
