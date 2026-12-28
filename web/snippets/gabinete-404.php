<?php
/**
 * El Gabinete Negro · Página de error 404 propia.
 *
 * El tema (author-writer-wda) muestra una página 404 fija en inglés («Oops! Page Not Found»).
 * Este fragmento muestra en su lugar la página 1444 («Página no encontrada», diseñada con Elementor),
 * manteniendo el código HTTP 404, y la deja fuera de los buscadores.
 *
 * Instalación: Code Snippets → Añadir nuevo → pegar este código (sin la primera línea «<?php») →
 * «Ejecutar en todas partes» → Guardar y activar. Para volver atrás, desactivar el fragmento.
 * Preparado por el Responsable Social Media y contenidos web, 18-12-2026.
 */

define( 'GABINETE_PAGINA_404', 1444 );

add_action( 'template_redirect', function () {
	if ( ! is_404() ) {
		return;
	}
	$pagina = get_post( GABINETE_PAGINA_404 );
	if ( ! $pagina || 'publish' !== $pagina->post_status ) {
		return; // Si la página no existe, se queda la 404 del tema.
	}

	global $wp_query, $post;
	$wp_query = new WP_Query( array( 'page_id' => GABINETE_PAGINA_404 ) );
	$wp_query->the_post();
	$post = $pagina;
	setup_postdata( $post );
	rewind_posts(); // La plantilla recorre la consulta desde el principio: sin esto, la página salía vacía.

	status_header( 404 );
	nocache_headers();

	$plantilla = defined( 'ELEMENTOR_PATH' ) ? ELEMENTOR_PATH . 'modules/page-templates/templates/header-footer.php' : '';
	if ( $plantilla && file_exists( $plantilla ) ) {
		include $plantilla; // Plantilla «Elementor Cabecera y pie», la misma que usan las demás páginas.
	} else {
		include get_page_template();
	}
	exit;
}, 99 );

// La página de error no debe aparecer en Google (Yoast SEO).
add_filter( 'wpseo_robots', function ( $robots ) {
	return is_page( GABINETE_PAGINA_404 ) ? 'noindex, follow' : $robots;
} );
