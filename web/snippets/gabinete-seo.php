<?php
/**
 * El Gabinete Negro · SEO de la web: direcciones, mapa del sitio y enlaces entre libros y blog (auditoría del 28-12-2026).
 *
 * 1. /tienda/ (daba error 404) y /shop/ llevan a la Librería; las categorías «coleccion-…» de la tienda, a la página de su colección.
 *    La ruta de navegación que lee Google en cada libro pasa a ser Portada › Librería › Colección › Libro.
 * 2. Fuera de Google y del mapa del sitio lo que no aporta: etiquetas, autor, categorías de la tienda, plantillas, carrito y pago.
 *    Las páginas siguen funcionando igual para quien las visita.
 * 3. Bloque «Del archivo» en la ficha de cada libro, con los artículos que lo enlazan y su episodio del podcast.
 *    Se mantiene solo: basta con que un artículo enlace a la ficha. Los episodios se añaden a mano en gabinete_seo_episodios().
 * 4. Títulos y descripciones para Google de web/seo/textos.json: se copian una vez a los campos de Yoast, donde se pueden editar.
 * 5. Autor, ISBN, formato y páginas de cada libro en los datos estructurados.
 * 6. Buscador de la web en español.
 *
 * Necesita Yoast SEO, WooCommerce y gabinete-ficha-libro.php (el bloque sale en su aviso «gabinete_ficha_antes_de_mas»).
 * Instalación: Code Snippets → pegar este código sin la primera línea «<?php» → «Ejecutar en todas partes» → Guardar.
 * Después, vaciar LiteSpeed y la CDN de Hostinger. Para volver atrás, desactivar el fragmento y vaciar las cachés.
 */

/* ---------- 1. Direcciones ---------- */

/** Página de una colección a partir de su categoría de la tienda, o '' si no tiene página propia. */
function gabinete_seo_pagina_coleccion( $termino ) {
	if ( ! $termino instanceof WP_Term || 0 !== strpos( $termino->slug, 'coleccion-' ) || ! function_exists( 'gabinete_ficha_pagina' ) ) {
		return '';
	}
	$url = gabinete_ficha_pagina( $termino );
	return is_string( $url ) && get_term_link( $termino ) !== $url ? $url : '';
}

// Antes que la redirección propia de WordPress (10) y que la página de error (99).
add_action( 'template_redirect', function () {
	if ( is_feed() || is_preview() ) {
		return;
	}
	$ruta    = trim( (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH ), '/' );
	$destino = preg_match( '~^(tienda|shop)(/page/\d+)?$~', $ruta ) ? home_url( '/libreria/' ) : '';
	if ( ! $destino && is_tax( 'product_cat' ) ) {
		$destino = gabinete_seo_pagina_coleccion( get_queried_object() );
	}
	if ( $destino ) {
		wp_safe_redirect( $destino, 301 );
		exit;
	}
}, 1 );

// Ruta de navegación de Yoast (la usan los datos estructurados de Google).
add_filter( 'wpseo_breadcrumb_links', function ( $ruta ) {
	if ( ! function_exists( 'is_product' ) || ! is_product() || count( $ruta ) < 2 ) {
		return $ruta;
	}
	$nueva     = array( $ruta[0], array( 'url' => home_url( '/libreria/' ), 'text' => 'Librería' ) );
	$coleccion = function_exists( 'gabinete_ficha_coleccion' ) ? gabinete_ficha_coleccion( get_queried_object_id() ) : null;
	$pagina    = gabinete_seo_pagina_coleccion( $coleccion );
	if ( $pagina ) {
		$nueva[] = array( 'url' => $pagina, 'text' => preg_replace( '/^Colección\s+/u', '', $coleccion->name ) );
	}
	$nueva[] = end( $ruta );
	return $nueva;
} );

/* ---------- 2. Lo que ve Google ---------- */

add_filter( 'wpseo_robots', function ( $robots ) {
	$fuera = is_tag() || is_author() || is_tax( 'product_cat' ) || is_singular( 'elementskit_template' ) || is_page( 'terminos_condiciones' );
	return $fuera ? 'noindex, follow' : $robots;
} );

add_filter( 'wpseo_sitemap_exclude_taxonomy', function ( $fuera, $taxonomia ) {
	return $fuera || in_array( $taxonomia, array( 'post_tag', 'product_cat' ), true );
}, 10, 2 );

add_filter( 'wpseo_sitemap_exclude_post_type', function ( $fuera, $tipo ) {
	return $fuera || 'elementskit_template' === $tipo;
}, 10, 2 );

add_filter( 'wpseo_sitemap_exclude_author', '__return_empty_array' );

// La tienda antigua (/shop/) encabezaba el mapa de productos.
add_filter( 'wpseo_sitemap_post_type_archive_link', function ( $enlace, $tipo ) {
	return 'product' === $tipo ? false : $enlace;
}, 10, 2 );

add_filter( 'wpseo_exclude_from_sitemap_by_post_ids', function ( $ids ) {
	foreach ( array( 'carrito-2', 'finalizar-compra-2', 'pagina-no-encontrada', 'terminos_condiciones' ) as $ruta ) {
		$pagina = get_page_by_path( $ruta );
		if ( $pagina ) {
			$ids[] = $pagina->ID;
		}
	}
	return $ids;
} );

/* ---------- 3. «Del archivo»: artículos y podcast en la ficha ---------- */

/** Episodios de Archivos Prohibidos: título, enlace e identificadores de los libros de los que hablan. */
function gabinete_seo_episodios() {
	return array(
		array( 'El Rey de Amarillo: el libro que no debía existir', 'https://www.ivoox.com/rey-amarillo-libro-no-audios-mp3_rf_174078184_1.html', array( 443, 899 ) ),
		array( 'Lovecraft y el abismo', 'https://www.ivoox.com/lovecraft-abismo-dagon-cthulhu-e-innsmouth-audios-mp3_rf_175022533_1.html', array( 424, 74, 1342 ) ),
		array( 'Poe y el nacimiento del terror psicológico', 'https://www.ivoox.com/edgar-allan-poe-nacimiento-del-terror-audios-mp3_rf_177808828_1.html', array( 514 ) ),
		array( 'Casas malditas', 'https://www.ivoox.com/casas-malditas-miedo-a-casa-en-audios-mp3_rf_182349407_1.html', array( 572 ) ),
		array( 'Drácula: los manuscritos perdidos de Bram Stoker', 'https://www.ivoox.com/dracula-manuscritos-perdidos-bram-stoker-audios-mp3_rf_183720193_1.html', array( 1283, 1300, 1431 ) ),
		array( 'Hombres lobo reales', 'https://www.ivoox.com/hombres-lobo-reales-jean-grenier-romasanta-los-audios-mp3_rf_184673935_1.html', array( 1349 ) ),
		array( 'La guerra de los mundos', 'https://go.ivoox.com/rf/185936595', array( 1435 ) ),
	);
}

/** Qué artículos publicados enlazan a cada libro: array( dirección del libro => array( artículo => nº de libros que enlaza ) ). */
function gabinete_seo_indice() {
	$indice = get_transient( 'gabinete_seo_indice' );
	if ( is_array( $indice ) ) {
		return $indice;
	}
	$indice = array();
	foreach ( get_posts( array( 'post_type' => 'post', 'post_status' => 'publish', 'numberposts' => -1 ) ) as $articulo ) {
		preg_match_all( '~/tienda/([a-z0-9-]+)~', $articulo->post_content, $m );
		$libros = array_unique( $m[1] );
		foreach ( $libros as $libro ) {
			$indice[ $libro ][ $articulo->ID ] = count( $libros );
		}
	}
	set_transient( 'gabinete_seo_indice', $indice, DAY_IN_SECONDS );
	return $indice;
}

// Al publicar, cambiar o retirar un artículo se rehace el índice y se renuevan las fichas de los libros que enlaza.
add_action( 'save_post_post', function ( $id, $articulo ) {
	if ( wp_is_post_revision( $id ) || wp_is_post_autosave( $id ) ) {
		return;
	}
	delete_transient( 'gabinete_seo_indice' );
	preg_match_all( '~/tienda/([a-z0-9-]+)~', $articulo->post_content, $m );
	foreach ( array_unique( $m[1] ) as $ruta ) {
		$libro = get_page_by_path( $ruta, OBJECT, 'product' );
		if ( $libro ) {
			do_action( 'litespeed_purge_post', $libro->ID );
		}
	}
}, 10, 2 );
add_action( 'transition_post_status', function ( $nuevo, $viejo, $articulo ) {
	if ( 'post' === $articulo->post_type && $nuevo !== $viejo ) {
		delete_transient( 'gabinete_seo_indice' ); // También cuando sale una entrada programada.
	}
}, 10, 3 );

/** Hasta tres artículos para un libro: primero el que empieza por su título y los que hablan de menos libros; después, los de su autor. */
function gabinete_seo_articulos( $id ) {
	$indice = gabinete_seo_indice();
	$ruta   = get_post_field( 'post_name', $id );
	$ficha  = get_post_meta( $id, 'gabinete_ficha', true );
	$ids    = $indice[ $ruta ] ?? array();
	foreach ( $ids as $a => $libros ) {
		if ( ! empty( $ficha['titulo'] ) && 0 === mb_stripos( get_the_title( $a ), $ficha['titulo'] ) ) {
			$ids[ $a ] = 0; // El título del artículo empieza por el del libro: va el primero.
		}
	}
	asort( $ids );
	$ids   = array_keys( $ids );
	$autor = empty( $ficha['autor'] ) ? false : get_term_by( 'slug', sanitize_title( $ficha['autor'] ), 'post_tag' );
	if ( $autor && count( $ids ) < 3 ) {
		$ids = array_merge( $ids, get_posts( array( 'post_type' => 'post', 'tag_id' => $autor->term_id, 'numberposts' => 3, 'exclude' => $ids, 'fields' => 'ids' ) ) );
	}
	return array_slice( $ids, 0, 3 );
}

add_action( 'gabinete_ficha_antes_de_mas', function ( $id ) {
	$articulos = gabinete_seo_articulos( $id );
	$episodios = array_filter( gabinete_seo_episodios(), function ( $e ) use ( $id ) {
		return in_array( (int) $id, $e[2], true );
	} );
	if ( ! $articulos && ! $episodios ) {
		return;
	}
	?>
<style>
#gfl .gfl-arch{list-style:none!important;border-top:1px solid var(--l)!important}
#gfl .gfl-arch li{border-bottom:1px solid var(--l)!important}
#gfl .gfl-arch a{display:grid!important;grid-template-columns:140px minmax(0,1fr);gap:24px;align-items:baseline;padding:20px 0!important}
#gfl .gfl-arch strong{font:600 23px/1.3 "Playfair Display",Georgia,serif!important;transition:color .2s}
#gfl .gfl-arch a:hover strong{color:var(--o)!important}
@media(max-width:760px){#gfl .gfl-arch a{grid-template-columns:minmax(0,1fr);gap:6px;padding:16px 0!important}#gfl .gfl-arch strong{font-size:20px!important}}
</style>
	<section class="gfl-s"><div class="gfl-w">
		<h2>Del archivo</h2>
		<ul class="gfl-arch">
			<?php foreach ( $articulos as $a ) : ?>
			<li><a href="<?php echo esc_url( get_permalink( $a ) ); ?>"><span class="gfl-r">Artículo</span><strong><?php echo esc_html( get_the_title( $a ) ); ?></strong></a></li>
			<?php endforeach; ?>
			<?php foreach ( $episodios as $e ) : ?>
			<li><a href="<?php echo esc_url( $e[1] ); ?>" rel="noopener"><span class="gfl-r">Podcast</span><strong><?php echo esc_html( $e[0] ); ?></strong></a></li>
			<?php endforeach; ?>
		</ul>
	</div></section>
	<?php
} );

/* ---------- 4. Títulos y descripciones para Google ---------- */

if ( ! defined( 'GABINETE_SEO_TEXTOS' ) ) {
	define( 'GABINETE_SEO_TEXTOS', '4ccb9dcbf5172a63b0cd71715c5514c75ceea52f' ); // Commit de gabinete-imagenes con web/seo/textos.json.
}

// Se importan al entrar en el escritorio, una vez por versión. Lo que había antes queda en la opción «gabinete_seo_textos_antes».
add_action( 'admin_init', function () {
	if ( wp_doing_ajax() || ! current_user_can( 'manage_woocommerce' ) || GABINETE_SEO_TEXTOS === get_option( 'gabinete_seo_textos' ) || get_transient( 'gabinete_seo_importando' ) ) {
		return;
	}
	set_transient( 'gabinete_seo_importando', 1, 5 * MINUTE_IN_SECONDS ); // Si falla, se reintenta pasados 5 minutos.
	$respuesta = wp_remote_get( 'https://raw.githubusercontent.com/ElGabineteNegro2026/gabinete-imagenes/' . GABINETE_SEO_TEXTOS . '/web/seo/textos.json', array( 'timeout' => 20 ) );
	$textos    = 200 === wp_remote_retrieve_response_code( $respuesta ) ? json_decode( wp_remote_retrieve_body( $respuesta ), true ) : null;
	if ( ! is_array( $textos ) || ! $textos ) {
		return;
	}
	$campos = array( 'titulo' => '_yoast_wpseo_title', 'descripcion' => '_yoast_wpseo_metadesc' );
	$antes  = get_option( 'gabinete_seo_textos_antes', array() );
	foreach ( $textos as $id => $t ) {
		if ( ! in_array( get_post_type( $id ), array( 'product', 'page' ), true ) ) {
			continue;
		}
		foreach ( array_intersect_key( $campos, $t ) as $clave => $campo ) {
			if ( ! isset( $antes[ $id ][ $clave ] ) ) {
				$antes[ $id ][ $clave ] = (string) get_post_meta( $id, $campo, true );
			}
			update_post_meta( $id, $campo, wp_slash( $t[ $clave ] ) );
		}
	}
	update_option( 'gabinete_seo_textos_antes', $antes, false );
	update_option( 'gabinete_seo_textos', GABINETE_SEO_TEXTOS );
	delete_transient( 'gabinete_seo_importando' );
	do_action( 'litespeed_purge_all' );
} );

/* ---------- 5. Datos del libro para Google ---------- */

/** Autores de un libro con su nombre completo: las antologías los llevan abreviados («Poe, Le Fanu y otros»). */
function gabinete_seo_autores( $texto ) {
	$completos = array(
		'Alcott'     => 'Louisa May Alcott',
		'Bécquer'    => 'Gustavo Adolfo Bécquer',
		'Bierce'     => 'Ambrose Bierce',
		'Bloch'      => 'Robert Bloch',
		'Chambers'   => 'Robert W. Chambers',
		'Conan Doyle' => 'Arthur Conan Doyle',
		'Hoffmann'   => 'E. T. A. Hoffmann',
		'Irving'     => 'Washington Irving',
		'Jacobs'     => 'W. W. Jacobs',
		'Le Fanu'    => 'Joseph Sheridan Le Fanu',
		'Long'       => 'Frank Belknap Long',
		'Lovecraft'  => 'H. P. Lovecraft',
		'Machen'     => 'Arthur Machen',
		'Marryat'    => 'Frederick Marryat',
		'Maupassant' => 'Guy de Maupassant',
		'Poe'        => 'Edgar Allan Poe',
		'Stevenson'  => 'Robert Louis Stevenson',
	);
	$autores = array();
	foreach ( preg_split( '/,\s+|\s+y\s+/u', $texto ) as $nombre ) {
		if ( '' !== $nombre && 'otros' !== $nombre ) {
			$autores[] = array( '@type' => 'Person', 'name' => $completos[ $nombre ] ?? $nombre );
		}
	}
	return $autores;
}

add_filter( 'woocommerce_structured_data_product', function ( $datos, $producto ) {
	if ( ! empty( $datos['description'] ) ) { // Fuera los botones de compra: «eBook | 2,99€».
		$datos['description'] = trim( preg_replace( array( '~^[^\n|]{0,40}\|\s*[\d.,]+\s*€\s*$~mu', '~\n{3,}~' ), array( '', "\n\n" ), $datos['description'] ) );
	}
	$f = get_post_meta( $producto->get_id(), 'gabinete_ficha', true );
	if ( empty( $f['autor'] ) || empty( $f['datos']['ISBN'] ) ) {
		return $datos;
	}
	$datos['@type']      = array( 'Product', 'Book' );
	$datos['author']     = gabinete_seo_autores( $f['autor'] );
	$datos['isbn']       = $f['datos']['ISBN'];
	$datos['gtin13']     = $f['datos']['ISBN'];
	$datos['inLanguage'] = 'es';
	$datos['publisher']  = array( '@type' => 'Organization', 'name' => 'El Gabinete Negro' );
	$datos['brand']      = array( '@type' => 'Brand', 'name' => 'El Gabinete Negro' );
	if ( ! empty( $f['datos']['Páginas'] ) ) {
		$datos['numberOfPages'] = (int) $f['datos']['Páginas'];
	}
	if ( preg_match( '~^\s*Tapa (dura|blanda)~u', $producto->single_add_to_cart_text(), $m ) ) {
		$datos['bookFormat'] = 'https://schema.org/' . ( 'dura' === $m[1] ? 'Hardcover' : 'Paperback' );
	}
	return $datos;
}, 10, 2 );

/* ---------- 6. Buscador ---------- */

// El tema trae este rótulo solo en inglés.
add_filter( 'gettext_author-writer-wda', function ( $traducido, $texto ) {
	return 'Search results for: ' === $texto ? 'Resultados para: ' : $traducido;
}, 10, 2 );
