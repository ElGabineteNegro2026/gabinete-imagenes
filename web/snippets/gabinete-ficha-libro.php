<?php
/**
 * El Gabinete Negro · Ficha de libro. Formato estándar de todo el catálogo (responsable, 27-12-2026).
 *
 * Se aplica sola a todos los productos de las categorías «coleccion-…» (los libros). El cuaderno y el curso no cambian.
 * - Título, sinopsis, precio, formatos (ebook, audiolibro…) y enlaces se leen de la ficha de WooCommerce.
 * - Autor, libro en 3D, láminas, fragmento y datos de edición salen de web/fichas/catalogo.json (repositorio gabinete-imagenes).
 *   Se importan a cada producto (dato «gabinete_ficha») al entrar en el escritorio, cada vez que cambia GABINETE_FICHA_VERSION.
 * - Un libro nuevo que aún no esté en el catálogo sale ya con este diseño, con la portada de la tienda.
 *
 * Instalación: Code Snippets → pegar este código sin la primera línea «<?php» → «Ejecutar en todas partes» → Guardar.
 * Para volver a la ficha antigua, desactivar el fragmento. Cómo añadir un libro: web/fichas/LEEME.md.
 */

if ( ! defined( 'GABINETE_FICHA_VERSION' ) ) {
	define( 'GABINETE_FICHA_VERSION', '4046fb1187abc98d7477c2475d0f05969d02cd19' ); // Commit de gabinete-imagenes con el catálogo y las imágenes.
}

function gabinete_ficha_base() {
	return 'https://raw.githubusercontent.com/ElGabineteNegro2026/gabinete-imagenes/' . GABINETE_FICHA_VERSION . '/web/fichas/';
}

/** Categoría de colección de un producto, o null si no es un libro. */
function gabinete_ficha_coleccion( $id ) {
	$terminos = get_the_terms( $id, 'product_cat' );
	foreach ( is_array( $terminos ) ? $terminos : array() as $t ) {
		if ( 0 === strpos( $t->slug, 'coleccion-' ) ) {
			return $t;
		}
	}
	return null;
}

/** ID del libro que se está viendo, o 0 si la página no es una ficha de libro. */
function gabinete_ficha_actual() {
	if ( ! function_exists( 'is_product' ) || ! is_product() ) {
		return 0;
	}
	$id = get_queried_object_id();
	return gabinete_ficha_coleccion( $id ) ? $id : 0;
}

function gabinete_ficha_euros( $n ) {
	return number_format( (float) $n, 2, ',', '.' ) . '&nbsp;€';
}

function gabinete_ficha_texto( $html ) {
	return trim( preg_replace( '/[\s\x{00a0}]+/u', ' ', html_entity_decode( wp_strip_all_tags( $html ), ENT_QUOTES, 'UTF-8' ) ) );
}

/** Los botones de la tienda se guardan como [su_button url="…"]eBook | 4,99€[/su_button]: aquí pasan a enlaces normales. */
function gabinete_ficha_html( $html ) {
	$html = preg_replace( '~\[su_button\b[^\]]*?\burl=["\']([^"\']+)["\'][^\]]*\](.*?)\[/su_button\]~is', '<a href="$1">$2</a>', $html );
	return strip_shortcodes( $html );
}

/** Los demás formatos, leídos de los enlaces «eBook | 4,99€» que ya lleva la ficha en WooCommerce. */
function gabinete_ficha_formatos( $producto ) {
	$formatos = array();
	preg_match_all( '~<a\b[^>]*\bhref=["\']([^"\']+)["\'][^>]*>(.*?)</a>~is', gabinete_ficha_html( $producto->get_short_description() . $producto->get_description() ), $enlaces, PREG_SET_ORDER );
	foreach ( $enlaces as $e ) {
		if ( ! preg_match( '~^(.+?)\s*\|\s*([\d.,]+)\s*€~u', gabinete_ficha_texto( $e[2] ), $m ) ) {
			continue;
		}
		$nombre = preg_match( '~audio~i', $m[1] ) ? 'Audiolibro' : ( preg_match( '~e-?book|kindle~i', $m[1] ) ? 'Ebook' : $m[1] );
		if ( ! isset( $formatos[ $nombre ] ) ) {
			$formatos[ $nombre ] = array( html_entity_decode( $e[1] ), str_replace( ',', '.', $m[2] ) );
		}
	}
	$orden = array_flip( array( 'Tapa dura', 'Tapa blanda', 'Ebook', 'Audiolibro' ) );
	uksort( $formatos, function ( $a, $b ) use ( $orden ) {
		return ( $orden[ $a ] ?? 9 ) <=> ( $orden[ $b ] ?? 9 );
	} );
	return $formatos;
}

/** Descripción de WooCommerce en párrafos limpios: sin estilos, sin enlaces de compra y sin el bloque «Ficha:». */
function gabinete_ficha_parrafos( $html ) {
	$html = gabinete_ficha_html( $html );
	$html = preg_replace( '~<a\b[^>]*>[^<]*(?:<(?!/a)[^<]*)*\|[^<]*€.*?</a>~isu', '', $html );
	$html = preg_replace( '~<(/?)(?:h[1-6])\b[^>]*>~i', '<$1h3>', wpautop( $html ) );
	$html = strip_tags( $html, '<p><h3><ul><ol><li><strong><em><b><i><br>' );
	$html = preg_replace( '~<(\w+)\s[^>]*>~', '<$1>', $html );
	preg_match_all( '~<(p|h3|ul|ol)>.*?</\1>~is', $html, $bloques );
	$salida = array();
	foreach ( $bloques[0] as $b ) {
		$texto = gabinete_ficha_texto( $b );
		if ( preg_match( '~^(Ficha( técnica)?:|Ficha( técnica)?$|Detalles del producto)|Peso del producto~iu', $texto ) ) {
			break;
		}
		if ( '' !== $texto ) {
			$salida[] = $b;
		}
	}
	return $salida;
}

/** Primeros párrafos de la descripción corta, unas 50-85 palabras. */
function gabinete_ficha_sinopsis( $parrafos ) {
	$salida = array();
	$total  = 0;
	foreach ( $parrafos as $p ) {
		$texto    = gabinete_ficha_texto( $p );
		$palabras = count( explode( ' ', $texto ) );
		if ( $salida && $total + $palabras > 85 ) {
			break;
		}
		$salida[] = $texto;
		$total   += $palabras;
		if ( $total >= 50 ) {
			break;
		}
	}
	return $salida;
}

/** Imagen del catálogo: la copia de la biblioteca de medios si ya existe; si no, la del repositorio. */
function gabinete_ficha_img( $img, $sizes, $carga ) {
	$copias = get_option( 'gabinete_ficha_copias', array() );
	$attr   = array( 'alt' => $img[3], 'sizes' => $sizes, 'loading' => $carga, 'decoding' => 'async' );
	if ( 'eager' === $carga ) {
		$attr['fetchpriority'] = 'high';
	}
	$html = empty( $copias[ $img[0] ] ) ? '' : wp_get_attachment_image( $copias[ $img[0] ], 'full', false, $attr );
	return $html ? $html : sprintf( '<img src="%s" width="%d" height="%d" alt="%s" loading="%s" decoding="async">', esc_url( gabinete_ficha_base() . 'img/' . $img[0] ), $img[1], $img[2], esc_attr( $img[3] ), esc_attr( $carga ) );
}

function gabinete_ficha_url( $img ) {
	$copias = get_option( 'gabinete_ficha_copias', array() );
	$url    = empty( $copias[ $img[0] ] ) ? '' : wp_get_attachment_url( $copias[ $img[0] ] );
	return $url ? $url : gabinete_ficha_base() . 'img/' . $img[0];
}

// Importa el catálogo al entrar en el escritorio, una vez por versión, y encarga la copia de las imágenes en segundo plano.
add_action( 'admin_init', function () {
	if ( wp_doing_ajax() || ! current_user_can( 'manage_woocommerce' ) || GABINETE_FICHA_VERSION === get_option( 'gabinete_ficha_version' ) || get_transient( 'gabinete_ficha_importando' ) ) {
		return;
	}
	set_transient( 'gabinete_ficha_importando', 1, 5 * MINUTE_IN_SECONDS ); // Si falla, se reintenta pasados 5 minutos.
	$respuesta = wp_remote_get( gabinete_ficha_base() . 'catalogo.json', array( 'timeout' => 20 ) );
	$catalogo  = 200 === wp_remote_retrieve_response_code( $respuesta ) ? json_decode( wp_remote_retrieve_body( $respuesta ), true ) : null;
	if ( ! is_array( $catalogo ) || ! $catalogo ) {
		return;
	}
	foreach ( $catalogo as $id => $ficha ) {
		if ( 'product' === get_post_type( $id ) ) {
			update_post_meta( $id, 'gabinete_ficha', wp_slash( $ficha ) );
			if ( function_exists( 'as_enqueue_async_action' ) ) {
				as_enqueue_async_action( 'gabinete_ficha_copiar', array( (int) $id ), 'gabinete' );
			}
		}
	}
	update_option( 'gabinete_ficha_version', GABINETE_FICHA_VERSION );
	delete_transient( 'gabinete_ficha_importando' );
	do_action( 'litespeed_purge_all' );
} );

// Copia a la biblioteca de medios las imágenes de un libro.
add_action( 'gabinete_ficha_copiar', function ( $producto ) {
	$ficha = get_post_meta( $producto, 'gabinete_ficha', true );
	if ( empty( $ficha['libro'] ) ) {
		return;
	}
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';
	$tamanos = function ( $t ) {
		return array_intersect_key( $t, array( 'medium' => 1, 'medium_large' => 1, 'woocommerce_single' => 1 ) );
	};
	add_filter( 'intermediate_image_sizes_advanced', $tamanos );
	$alt = $ficha['titulo'] . ', de ' . $ficha['autor'];
	foreach ( array_merge( array( $ficha['libro'] ), $ficha['laminas'] ) as $img ) {
		wp_cache_delete( 'gabinete_ficha_copias', 'options' ); // Puede haber otra copia en marcha.
		$copias = get_option( 'gabinete_ficha_copias', array() );
		if ( ! empty( $copias[ $img[0] ] ) && get_post( $copias[ $img[0] ] ) ) {
			continue;
		}
		$id = media_sideload_image( gabinete_ficha_base() . 'img/' . $img[0], $producto, isset( $img[3] ) ? $img[3] : $alt, 'id' );
		if ( is_wp_error( $id ) ) {
			continue;
		}
		update_post_meta( $id, '_wp_attachment_image_alt', isset( $img[3] ) ? $img[3] : $alt );
		wp_cache_delete( 'gabinete_ficha_copias', 'options' );
		$copias            = get_option( 'gabinete_ficha_copias', array() );
		$copias[ $img[0] ] = $id;
		update_option( 'gabinete_ficha_copias', $copias, false );
	}
	remove_filter( 'intermediate_image_sizes_advanced', $tamanos );
	do_action( 'litespeed_purge_post', $producto );
} );

// En las fichas de libro, cambia las piezas de WooCommerce por el diseño propio.
// Los datos estructurados para Google (woocommerce_single_product_summary, 60) se conservan.
add_action( 'wp', function () {
	if ( ! gabinete_ficha_actual() ) {
		return;
	}
	remove_action( 'woocommerce_before_single_product_summary', 'woocommerce_show_product_sale_flash', 10 );
	remove_action( 'woocommerce_before_single_product_summary', 'woocommerce_show_product_images', 20 );
	remove_action( 'woocommerce_single_product_summary', 'woocommerce_template_single_title', 5 );
	remove_action( 'woocommerce_single_product_summary', 'woocommerce_template_single_rating', 10 );
	remove_action( 'woocommerce_single_product_summary', 'woocommerce_template_single_price', 10 );
	remove_action( 'woocommerce_single_product_summary', 'woocommerce_template_single_excerpt', 20 );
	remove_action( 'woocommerce_single_product_summary', 'woocommerce_template_single_add_to_cart', 30 );
	remove_action( 'woocommerce_single_product_summary', 'woocommerce_template_single_meta', 40 );
	remove_action( 'woocommerce_single_product_summary', 'woocommerce_template_single_sharing', 50 );
	remove_action( 'woocommerce_after_single_product_summary', 'woocommerce_output_product_data_tabs', 10 );
	remove_action( 'woocommerce_after_single_product_summary', 'woocommerce_upsell_display', 15 );
	remove_action( 'woocommerce_after_single_product_summary', 'woocommerce_output_related_products', 20 );
	add_action( 'woocommerce_before_single_product_summary', 'gabinete_ficha_pintar', 20 );
} );

add_filter( 'body_class', function ( $clases ) {
	if ( gabinete_ficha_actual() ) {
		$clases[] = 'gabinete-ficha';
	}
	return $clases;
} );

add_action( 'wp_enqueue_scripts', function () {
	if ( gabinete_ficha_actual() ) {
		wp_enqueue_style( 'gabinete-ficha-letras', 'https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=Cormorant+Garamond:ital,wght@0,500;0,700;1,500&family=Playfair+Display:wght@600&display=swap', array(), null );
	}
} );

/** Página de la colección (/coleccion-camara-sellada/, /archivo-lupin/…); si no existe, su categoría de la tienda. */
function gabinete_ficha_pagina( $coleccion ) {
	foreach ( array( $coleccion->slug, str_replace( 'coleccion-', '', $coleccion->slug ) ) as $ruta ) {
		$pagina = get_page_by_path( $ruta );
		if ( $pagina && 'publish' === $pagina->post_status ) {
			return get_permalink( $pagina );
		}
	}
	return get_term_link( $coleccion );
}

/** Los cuatro libros siguientes de la misma colección. */
function gabinete_ficha_mas( $id, $coleccion ) {
	$ids = wc_get_products( array( 'category' => array( $coleccion->slug ), 'status' => 'publish', 'limit' => -1, 'orderby' => 'ID', 'order' => 'DESC', 'return' => 'ids' ) );
	$pos = array_search( $id, $ids, true );
	if ( false !== $pos ) {
		$ids = array_merge( array_slice( $ids, $pos + 1 ), array_slice( $ids, 0, $pos ) );
	}
	return array_slice( $ids, 0, 4 );
}

function gabinete_ficha_pintar() {
	global $product;
	$id = gabinete_ficha_actual();
	if ( ! $id || ! $product instanceof WC_Product ) {
		return;
	}
	$coleccion = gabinete_ficha_coleccion( $id );
	$nombre    = trim( preg_replace( '/^(Colección|El)\s+/u', '', $coleccion->name ) );
	$f         = get_post_meta( $id, 'gabinete_ficha', true );
	$f         = wp_parse_args( is_array( $f ) ? $f : array(), array(
		'titulo'      => $product->get_name(),
		'autor'       => '',
		'subtitulo'   => '',
		'volumen'     => '',
		'sinopsis'    => '',
		'libro'       => array(),
		'laminas'     => array(),
		'dentro'      => '',
		'fragmento'   => array(),
		'obra'        => '',
		'obra_titulo' => 'La obra',
		'datos'       => array(),
	) );
	$amazon  = $product->is_type( 'external' ) ? $product->get_product_url() : '';
	$boton   = $amazon ? '<a class="gfl-b" href="' . esc_url( $amazon ) . '" rel="nofollow noopener">Comprar en Amazon</a>' : '';
	$precio  = '' === $product->get_price() ? '' : gabinete_ficha_euros( wc_get_price_to_display( $product ) );
	$formato = preg_match( '~^\s*(Tapa [^|]+?)\s*\|~u', $product->single_add_to_cart_text(), $m ) ? $m[1] : '';
	$otros   = gabinete_ficha_formatos( $product );
	unset( $otros[ $formato ] );
	$sinopsis = $f['sinopsis'] ? array( $f['sinopsis'] ) : gabinete_ficha_sinopsis( gabinete_ficha_parrafos( $product->get_short_description() ) );
	$obra     = $f['obra'];
	if ( ! $obra ) {
		$leido = implode( ' ', $sinopsis );
		foreach ( gabinete_ficha_parrafos( $product->get_description() ) as $p ) {
			if ( false === strpos( $leido, gabinete_ficha_texto( $p ) ) ) { // Lo que ya se lee arriba no se repite.
				$obra .= $p;
			}
		}
	}
	$datos = $f['datos'] ? $f['datos'] : array( 'Colección' => $nombre );
	if ( $formato ) {
		$datos = array_slice( $datos, 0, 1, true ) + array( 'Formato' => $formato ) + $datos;
	}
	?>
<style>
/* El tema fuerza letras y colores con !important: por eso las reglas de #gfl también lo llevan. */
.gabinete-ficha{--n:#0B0B0B;--o:#C9A24B;--v:#0F3D2E;--vo:#0a1f19;--c:#EFE6D2;--c2:#bdb5a3;--l:rgba(201,162,75,.3);overflow-x:clip}
.gabinete-ficha .wpdevart-woo-container{background:var(--n)}
.gabinete-ficha .wpdevart-main-woo-container,.gabinete-ficha .wpdevart-woo-product-list-full-width,.gabinete-ficha .wpdevart-woocommerce{max-width:none;width:100%;margin:0;padding:0}
.gabinete-ficha.woocommerce div.product{margin:0;padding:0}
.gabinete-ficha.woocommerce div.product div.summary{display:none}
#gfl{background:var(--n)!important;color:var(--c)!important;font:500 21px/1.5 "Cormorant Garamond",Georgia,serif!important;text-align:left!important}
.gfl *{box-sizing:border-box}
#gfl :is(h1,h2,h3,p,ul,ol,li,dl,dt,dd,a,small,em,figure,figcaption,button){margin:0!important;padding:0!important;color:inherit!important;font:inherit!important;letter-spacing:normal!important;text-transform:none!important;text-align:inherit!important;text-decoration:none!important;border:0!important;background:none!important}
#gfl em{font-style:italic!important}
#gfl strong{font-weight:700!important;color:inherit!important}
#gfl img{display:block!important;max-width:100%!important;height:auto!important;margin:0!important;box-shadow:none!important;border-radius:0!important}
.gfl-w{max-width:1160px;margin:0 auto;padding:0 28px}
.gfl-hero{background:radial-gradient(ellipse at 27% 45%,var(--v),transparent 58%)}
#gfl .gfl-miga{padding-top:26px!important;font-size:18px!important;color:var(--c2)!important}
#gfl .gfl-miga a:hover,#gfl .gfl-rel a:hover h3{color:var(--o)!important}
.gfl-g{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:64px;align-items:center;padding:26px 0 64px}
.gfl-lib{display:flex;justify-content:center}
#gfl .gfl-lib img{width:400px!important}
#gfl .gfl-r{font:500 13px/1.5 Cinzel,Georgia,serif!important;letter-spacing:.14em!important;text-transform:uppercase!important;color:var(--o)!important}
#gfl h1{font:600 60px/1.08 "Playfair Display",Georgia,serif!important;margin:12px 0 10px!important}
#gfl h2{font:600 36px/1.2 "Playfair Display",Georgia,serif!important;margin-bottom:22px!important}
#gfl .gfl-au{font-size:25px!important;font-style:italic!important;color:var(--o)!important}
#gfl .gfl-sub{color:var(--c2)!important;margin-bottom:22px!important}
#gfl .gfl-sin{font-size:23px!important;max-width:33em!important}
#gfl .gfl-sin+.gfl-sin{margin-top:12px!important}
#gfl .gfl-tapa img{width:320px!important;border:1px solid var(--l)!important}
.gfl-compra{margin-top:28px;border-top:1px solid var(--l);padding-top:24px;display:flex;align-items:center;gap:26px}
#gfl .gfl-precio{font:600 34px/1.3 "Playfair Display",Georgia,serif!important;white-space:nowrap!important}
#gfl .gfl-precio small{display:block!important;font:500 18px/1.4 "Cormorant Garamond",Georgia,serif!important;color:var(--c2)!important}
#gfl .gfl-b{display:block!important;background:var(--o)!important;color:var(--n)!important;font:700 16px/1.4 Cinzel,Georgia,serif!important;padding:19px 34px!important;text-align:center!important;transition:background .2s!important}
#gfl .gfl-b:hover{background:#dcb966!important;color:var(--n)!important}
#gfl a:focus-visible{outline:2px solid var(--c)!important;outline-offset:3px!important}
#gfl .gfl-for{display:flex!important;flex-wrap:wrap!important;gap:12px!important;list-style:none!important;margin-top:20px!important}
#gfl .gfl-for a{display:flex!important;align-items:baseline!important;gap:12px!important;border:1px solid var(--l)!important;padding:11px 18px!important;font-size:19px!important;transition:border-color .2s!important}
#gfl .gfl-for a:hover{border-color:var(--o)!important}
#gfl .gfl-for b{font-weight:700!important;color:var(--o)!important;white-space:nowrap!important}
#gfl .gfl-nota{font-size:18px!important;color:var(--c2)!important;margin-top:14px!important}
.gfl-s{padding:64px 0;border-top:1px solid var(--l)}
.gfl-lam{background:var(--vo)}
.gfl-lams{display:grid;grid-template-columns:4fr 4fr 5fr;gap:48px;align-items:center}
#gfl .gfl-lams img{border:1px solid var(--l)!important;width:100%!important}
#gfl .gfl-lams a{display:block!important;cursor:zoom-in!important}
#gfl .gfl-lams a:hover img{border-color:var(--o)!important}
#gfl figcaption{font-size:18px!important;line-height:1.35!important;color:var(--c2)!important;margin-top:12px!important}
#gfl .gfl-lee{background:var(--c)!important;color:#1d1a15!important}
.gfl-hoja{max-width:720px;margin:0 auto}
#gfl .gfl-lee .gfl-r{color:#7a5a1a!important}
#gfl .gfl-lee h2{margin:8px 0 26px!important}
#gfl .gfl-lee .gfl-txt p{font-size:23px!important;line-height:1.55!important}
#gfl .gfl-txt p+p{margin-top:14px!important}
#gfl .gfl-lee .gfl-txt p:first-child::first-letter{font:600 1.6em/1 "Playfair Display",Georgia,serif;color:#7a5a1a}
#gfl .gfl-lee .gfl-b{display:inline-block!important;margin-top:30px!important;background:var(--v)!important;color:var(--c)!important}
#gfl .gfl-lee .gfl-b:hover{background:var(--vo)!important;color:var(--c)!important}
.gfl-d{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:72px}
#gfl .gfl-d :is(p,ul,ol)+:is(p,ul,ol,h3){margin-top:16px!important}
#gfl .gfl-d h3{font:600 24px/1.3 "Playfair Display",Georgia,serif!important}
#gfl .gfl-d :is(ul,ol)+h3,#gfl .gfl-d h3+*{margin-top:16px!important}
#gfl .gfl-d :is(ul,ol){padding-left:22px!important;list-style:disc outside!important}
#gfl .gfl-d li{display:list-item!important;padding:3px 0!important}
#gfl .gfl-d li::marker{color:var(--o)}
#gfl dl{display:grid!important;grid-template-columns:auto 1fr!important;font-size:20px!important;align-content:start!important}
#gfl :is(dt,dd){padding:9px 0!important;border-bottom:1px solid var(--l)!important}
#gfl dt{color:var(--o)!important;padding-right:24px!important}
#gfl dd{overflow-wrap:anywhere!important}
.gfl-rel{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px}
#gfl .gfl-rel img{width:100%!important;aspect-ratio:2/3!important;object-fit:cover!important}
#gfl .gfl-rel h3{font:600 20px/1.25 "Playfair Display",Georgia,serif!important;margin:16px 0 4px!important}
#gfl .gfl-rel p{color:var(--c2)!important;font-size:19px!important;line-height:1.3!important}
.gfl-fija{display:none}
#gfl-visor{border:0;padding:0;background:none;max-width:96vw;max-height:96vh;margin:auto;overflow:visible}
#gfl-visor::backdrop{background:rgba(0,0,0,.88)}
#gfl-visor img{display:block!important;width:auto!important;height:auto!important;max-width:94vw!important;max-height:88vh!important;margin:0 auto!important}
#gfl-visor button{position:fixed!important;top:14px!important;right:14px!important;background:#0B0B0B!important;color:#EFE6D2!important;border:1px solid #C9A24B!important;border-radius:0!important;padding:10px 18px!important;font:500 14px/1.4 Cinzel,Georgia,serif!important;cursor:pointer!important}
/* Pestaña de cookies: en el móvil, por encima de la barra de compra */
@media(max-width:760px){.gabinete-ficha #cmplz-manage-consent .cmplz-manage-consent{animation:none!important;bottom:74px!important}}
/* Pie de página: mismos colores y letras, solo en las fichas de libro */
.gabinete-ficha .ekit-template-content-footer .elementor>.e-con{background-color:var(--vo)!important;border-top:1px solid var(--l)}
.gabinete-ficha .ekit-template-content-footer :is(p,a,span){font-family:"Cormorant Garamond",Georgia,serif!important;font-size:18px!important;font-weight:500!important;line-height:1.45!important}
.gabinete-ficha .ekit-template-content-footer .elementor-element-12d93164 p{font:600 32px/1.25 "Playfair Display",Georgia,serif!important;max-width:11em} /* «No publicamos libros. Rescatamos piezas.» */
.gabinete-ficha .ekit-template-content-header .ekit-menu-nav-link{font-family:Cinzel,Georgia,serif!important;font-weight:500!important;font-size:13px!important}
@media(max-width:1000px){.gfl-g{gap:36px}#gfl h1{font-size:46px!important}.gfl-compra{flex-direction:column;align-items:stretch;gap:18px}.gfl-lams{gap:28px}.gfl-d{gap:44px}}
@media(max-width:760px){#gfl{font-size:20px!important}.gfl-w{padding:0 20px}
.gfl-hero{background:radial-gradient(ellipse at 50% 22%,var(--v),transparent 60%)}
.gfl-g{grid-template-columns:minmax(0,1fr);gap:26px;padding:16px 0 44px}
#gfl .gfl-miga{padding-top:16px!important;font-size:17px!important}
#gfl .gfl-lib img{width:230px!important}
#gfl h1{font-size:42px!important}#gfl h2{font-size:30px!important}#gfl .gfl-sin{font-size:21px!important}
.gfl-s{padding:44px 0}
.gfl-lams{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;align-items:start}.gfl-lams div{grid-column:1/-1;order:-1}#gfl figcaption{font-size:16px!important}
#gfl .gfl-lee .gfl-txt p{font-size:21px!important}#gfl .gfl-lee .gfl-b{display:block!important}#gfl .gfl-for a{padding:11px 14px!important}#gfl .gfl-tapa img{width:200px!important}
.gfl-d{grid-template-columns:minmax(0,1fr);gap:40px}
.gfl-rel{grid-template-columns:repeat(2,minmax(0,1fr));gap:26px 16px}#gfl .gfl-rel h3{font-size:18px!important}
.gfl-fija{display:flex;position:fixed;z-index:900;bottom:0;left:0;right:0;background:var(--n);border-top:1px solid var(--o);padding:11px 16px calc(11px + env(safe-area-inset-bottom));justify-content:space-between;align-items:center;gap:14px}
#gfl .gfl-fija .gfl-precio{font-size:23px!important}#gfl .gfl-fija .gfl-b{font-size:14px!important;padding:15px 18px!important}
.gabinete-ficha .ekit-template-content-footer{padding-bottom:76px;background:var(--vo)}}
</style>
<div class="gfl" id="gfl">
	<div class="gfl-hero"><div class="gfl-w">
		<p class="gfl-miga"><a href="<?php echo esc_url( home_url( '/libreria/' ) ); ?>">Librería</a> / <a href="<?php echo esc_url( gabinete_ficha_pagina( $coleccion ) ); ?>"><?php echo esc_html( $nombre ); ?></a></p>
		<div class="gfl-g">
			<?php if ( $f['libro'] ) : ?>
			<div class="gfl-lib"><?php echo gabinete_ficha_img( array( $f['libro'][0], $f['libro'][1], $f['libro'][2], $f['titulo'] . ', de ' . $f['autor'] . ': el libro de pie, con su portada y su lomo' ), '(max-width:760px) 230px, 400px', 'eager' ); ?></div>
			<?php else : ?>
			<div class="gfl-lib gfl-tapa"><?php echo $product->get_image( 'woocommerce_single', array( 'loading' => 'eager', 'alt' => 'Portada de ' . $product->get_name() ) ); ?></div>
			<?php endif; ?>
			<div>
				<p class="gfl-r"><?php echo esc_html( $nombre . ( $f['volumen'] ? ', ' . $f['volumen'] : '' ) ); ?></p>
				<h1><?php echo esc_html( $f['titulo'] ); ?></h1>
				<?php if ( $f['autor'] ) : ?><p class="gfl-au"><?php echo esc_html( $f['autor'] ); ?></p><?php endif; ?>
				<p class="gfl-sub"><?php echo esc_html( $f['subtitulo'] ); ?></p>
				<?php foreach ( $sinopsis as $p ) : ?><p class="gfl-sin"><?php echo esc_html( $p ); ?></p><?php endforeach; ?>
				<div class="gfl-compra">
					<p class="gfl-precio"><?php echo $precio; ?><small><?php echo esc_html( $formato . ( $formato && ! empty( $datos['Páginas'] ) ? ', ' . $datos['Páginas'] . ' páginas' : '' ) ); ?></small></p>
					<?php echo $boton; ?>
				</div>
				<?php if ( $otros ) : ?>
				<ul class="gfl-for" aria-label="Otros formatos">
					<?php foreach ( $otros as $tipo => $o ) : ?>
					<li><a href="<?php echo esc_url( $o[0] ); ?>" rel="nofollow noopener"><?php echo esc_html( $tipo ); ?> <b><?php echo gabinete_ficha_euros( $o[1] ); ?></b></a></li>
					<?php endforeach; ?>
				</ul>
				<?php endif; ?>
				<?php if ( $boton ) : ?><p class="gfl-nota">La compra y el envío los gestiona Amazon.</p><?php endif; ?>
			</div>
		</div>
	</div></div>
	<?php if ( $f['laminas'] ) : ?>
	<section class="gfl-s gfl-lam"><div class="gfl-w gfl-lams">
		<?php foreach ( $f['laminas'] as $lamina ) : ?>
		<figure><a class="gfl-ver" href="<?php echo esc_url( gabinete_ficha_url( $lamina ) ); ?>" aria-label="Ampliar: <?php echo esc_attr( $lamina[3] ); ?>"><?php echo gabinete_ficha_img( $lamina, '(max-width:760px) 50vw, 340px', 'lazy' ); ?></a><figcaption><?php echo esc_html( $lamina[3] ); ?></figcaption></figure>
		<?php endforeach; ?>
		<div><h2>El libro por dentro</h2><p><?php echo esc_html( $f['dentro'] ); ?></p></div>
	</div></section>
	<?php endif; ?>
	<?php if ( ! empty( $f['fragmento']['texto'] ) ) : ?>
	<section class="gfl-s gfl-lee"><div class="gfl-w"><div class="gfl-hoja">
		<p class="gfl-r">Empieza a leer</p>
		<h2><?php echo esc_html( $f['fragmento']['titulo'] ); ?></h2>
		<div class="gfl-txt"><?php echo wp_kses_post( $f['fragmento']['texto'] ); ?></div>
		<?php if ( $amazon ) : ?><a class="gfl-b" href="<?php echo esc_url( $amazon ); ?>" rel="nofollow noopener">Seguir leyendo en el libro</a><?php endif; ?>
	</div></div></section>
	<?php endif; ?>
	<section class="gfl-s"><div class="gfl-w gfl-d">
		<div><h2><?php echo esc_html( $f['obra_titulo'] ); ?></h2><?php echo wp_kses_post( $obra ); ?></div>
		<dl><?php foreach ( $datos as $dato => $valor ) : ?><dt><?php echo esc_html( $dato ); ?></dt><dd><?php echo esc_html( $valor ); ?></dd><?php endforeach; ?></dl>
	</div></section>
	<?php do_action( 'gabinete_ficha_antes_de_mas', $id ); // «Del archivo»: artículos y podcast (gabinete-seo.php). ?>
	<section class="gfl-s"><div class="gfl-w">
		<h2>Más piezas de <?php echo esc_html( $nombre ); ?></h2>
		<div class="gfl-rel">
		<?php
		foreach ( gabinete_ficha_mas( $id, $coleccion ) as $otro_id ) {
			$otro = wc_get_product( $otro_id );
			$g    = get_post_meta( $otro_id, 'gabinete_ficha', true );
			printf(
				'<a href="%s">%s<h3>%s</h3><p>%s%s</p></a>',
				esc_url( $otro->get_permalink() ),
				$otro->get_image( 'medium_large', array( 'loading' => 'lazy', 'alt' => 'Portada de ' . ( empty( $g['titulo'] ) ? $otro->get_name() : $g['titulo'] . ', de ' . $g['autor'] ), 'sizes' => '(max-width:760px) 50vw, 260px' ) ),
				esc_html( empty( $g['titulo'] ) ? trim( explode( ':', $otro->get_name() )[0] ) : $g['titulo'] ),
				empty( $g['autor'] ) ? '' : esc_html( $g['autor'] ) . '<br>',
				gabinete_ficha_euros( wc_get_price_to_display( $otro ) )
			);
		}
		?>
		</div>
	</div></section>
	<?php if ( $boton ) : ?>
	<div class="gfl-fija"><p class="gfl-precio"><?php echo $precio; ?></p><?php echo $boton; ?></div>
	<?php endif; ?>
</div>
<?php if ( $f['laminas'] ) : ?>
<dialog id="gfl-visor" aria-label="Imagen ampliada"><img src="data:," alt=""><button type="button">Cerrar</button></dialog>
<script>
(function(){var v=document.getElementById('gfl-visor');if(!v||!v.showModal)return;var i=v.querySelector('img');
document.querySelectorAll('#gfl .gfl-ver').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();i.src=a.href;i.alt=a.querySelector('img').alt;v.showModal();});});
v.addEventListener('click',function(){v.close();});})();
</script>
<?php endif; ?>
	<?php
}
