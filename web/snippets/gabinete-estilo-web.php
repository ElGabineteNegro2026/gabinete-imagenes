<?php
/**
 * El Gabinete Negro · Estilo de toda la web y librería (responsable, 28-12-2026).
 *
 * Mismas letras y colores que las fichas de libro en todas las páginas:
 * - Playfair Display (títulos), Cinzel (rótulos, menú y botones) y Cormorant Garamond (texto).
 * - Negro #0B0B0B, verdes #0A1F19 y #0F3D2E, dorado #C9A24B y crema #EFE6D2.
 *
 * No modifica las páginas: traduce sus letras y colores al servirlas (hojas de estilo de Elementor, del tema y del aviso de cookies),
 * así que lo que se edite después en Elementor sale también con el estilo de la casa. La página «Librería» (34) se pinta desde aquí.
 *
 * Instalación: Code Snippets → pegar este código sin la primera línea «<?php» → «Ejecutar en todas partes» → Guardar y vaciar la caché.
 * Para volver al aspecto anterior, desactivar el fragmento y vaciar la caché. La librería usa datos y funciones de gabinete-ficha-libro.php.
 */

if ( ! defined( 'GABINETE_ESTILO_VERSION' ) ) {
	define( 'GABINETE_ESTILO_VERSION', '1' ); // Subir el número al cambiar gabinete_estilo_css(): rehace las hojas traducidas.
}

/** Colores que había en la web → paleta de la casa. */
function gabinete_estilo_colores( $css ) {
	$mapa = array(
		'C9A24B'                => 'C4BF60 C5A374 C7A475 F55D5D 6EC1E4 3B29FF',
		'DCB966'                => 'D7D28C D6D07A E8CF8C',
		'EFE6D2'                => 'FFFFFF F2F0E7 CECEC3 D5D5D5 EBEBEB F5F5F5 D8D8D8 FFFDFD F8F8F8 F9F9F9',
		'BDB5A3'                => 'A5A99B 8D978F 7A7A7A C9B29F 69727D',
		'0B0B0B'                => '000000 040303 040304 080D0C 08110E 121212 0C0C0C 020202 222222 333333',
		'0A1F19'                => '0C1F1A 191921 0A1512 0F1F1A 2F3133',
		'rgba(201,162,75,.3)'   => '433E37 343434 383838 3E3E53 2D3A30',
		'rgba(15,61,46,.28)'    => '101A16',
	);
	static $tabla = null;
	if ( null === $tabla ) {
		$tabla = array();
		foreach ( $mapa as $nuevo => $viejos ) {
			foreach ( explode( ' ', $viejos ) as $viejo ) {
				$tabla[ $viejo ] = $nuevo;
			}
		}
	}
	$css = preg_replace_callback( '~#([0-9a-f]{6})([0-9a-f]{2})?\b~i', function ( $m ) use ( $tabla ) {
		$nuevo = $tabla[ strtoupper( $m[1] ) ] ?? '';
		if ( '' === $nuevo ) {
			return $m[0];
		}
		return 'r' === $nuevo[0] ? $nuevo : '#' . $nuevo . ( $m[2] ?? '' );
	}, $css );
	$css = preg_replace( '~#fff\b~i', '#EFE6D2', $css );
	return preg_replace( '~\b196\s*,\s*191\s*,\s*96\b~', '201,162,75', $css );
}

/**
 * Traduce una hoja de estilos: colores y letras. $tema = true para el CSS del tema, que fija tamaños sin decir la letra.
 * Cormorant se ve más pequeña que Roboto o Alegreya a igual tamaño: por eso el texto crece.
 */
function gabinete_estilo_css( $css, $tema = false ) {
	$css    = gabinete_estilo_colores( $css );
	$letras = array(
		'titulo' => '"Playfair Display",Georgia,serif',
		'rotulo' => 'Cinzel,Georgia,serif',
		'texto'  => '"Cormorant Garamond",Georgia,serif',
	);
	$clase  = array(); // Qué letra lleva cada selector, para ajustar también sus tamaños de móvil.
	$nuevo  = preg_replace_callback( '~([^{}]++)\{([^{}]*+)\}~', function ( $m ) use ( &$clase, $letras, $tema ) {
		$sel = trim( $m[1] );
		$r   = $m[2];
		if ( '@' === ( $sel[0] ?? '' ) || false === strpos( $r, 'font' ) ) {
			return $m[0];
		}
		$px = preg_match( '~font-size:\s*([\d.]+)px~', $r, $t ) ? (float) $t[1] : 0;
		if ( preg_match( '~font-family:\s*"?(Roboto Slab|Roboto|Inter|Archivo|Quicksand|Alegreya)\b~', $r, $f ) ) {
			if ( 'Roboto Slab' === $f[1] || $px >= 34 ) {
				$clase[ $sel ] = 'titulo';
			} elseif ( preg_match( '~letter-spacing:\s*(?:[1-9]|0?\.\d)~', $r ) || preg_match( '~button|btn|menu|nav~i', $sel ) ) {
				$clase[ $sel ] = 'rotulo';
			} else {
				$clase[ $sel ] = 'texto';
			}
			$r = preg_replace( '~font-family:[^;}]+~', 'font-family:' . $letras[ $clase[ $sel ] ], $r );
		}
		if ( ! isset( $clase[ $sel ] ) && preg_match( '~text-transform:\s*uppercase~', $r ) && preg_match( '~letter-spacing:\s*0?\.?\d*[1-9]~', $r ) ) {
			$clase[ $sel ] = 'rotulo'; // Versalitas sueltas que heredan la letra.
			$r             = rtrim( $r, "; \n\t" ) . ';font-family:' . $letras['rotulo'];
		}
		$que = $clase[ $sel ] ?? ( $tema && ! preg_match( '~\bh[1-6]\b|title|button|submit|logo|menu~i', $sel ) ? 'texto' : '' );
		if ( '' === $que ) {
			return $m[1] . '{' . $r . '}';
		}
		$r = preg_replace_callback( '~(font-size|font-weight|line-height|letter-spacing):\s*([\d.]+)(px)?(?=[;}\s!]|$)~', function ( $p ) use ( $que ) {
			$n = (float) $p[2];
			if ( 'font-weight' === $p[1] ) {
				$n = 'titulo' === $que ? 600 : ( $n >= 600 ? 700 : 500 );
			} elseif ( 'font-size' === $p[1] && 'texto' === $que ) {
				$n = max( 17, round( $n * 1.2 ) );
			} elseif ( 'font-size' === $p[1] && 'rotulo' === $que ) {
				$n = max( 13, $n );
			} elseif ( 'line-height' === $p[1] && 'texto' === $que && ! empty( $p[3] ) ) {
				$n = round( $n * 1.15 );
			} elseif ( 'letter-spacing' === $p[1] && 'rotulo' === $que ) {
				$n = min( 1.8, $n );
			}
			return $p[1] . ':' . $n . ( $p[3] ?? '' );
		}, $r );
		return $m[1] . '{' . $r . '}';
	}, $css );
	if ( null === $nuevo ) {
		return $css;
	}
	// Letras generales de Elementor.
	$nuevo = preg_replace( '~(--e-global-typography-(?:primary|secondary)-font-family):[^;}]+~', '$1:"Playfair Display"', $nuevo );
	$nuevo = preg_replace( '~(--e-global-typography-text-font-family):[^;}]+~', '$1:"Cormorant Garamond"', $nuevo );
	$nuevo = preg_replace( '~(--e-global-typography-accent-font-family):[^;}]+~', '$1:Cinzel', $nuevo );
	$nuevo = preg_replace( '~(--e-global-typography-text-font-weight):400~', '$1:500', $nuevo );
	return $nuevo;
}

/** Dirección de la copia traducida de una hoja de estilos de uploads; si algo falla, la original. */
function gabinete_estilo_hoja( $url ) {
	$sube = wp_get_upload_dir();
	$ruta = strtok( $url, '?' );
	if ( 0 !== strpos( $ruta, $sube['baseurl'] . '/' ) ) {
		return $url;
	}
	$fichero = $sube['basedir'] . substr( $ruta, strlen( $sube['baseurl'] ) );
	if ( false !== strpos( $fichero, '..' ) || ! is_readable( $fichero ) ) {
		return $url;
	}
	$nombre = basename( $fichero, '.css' ) . '-' . substr( md5( GABINETE_ESTILO_VERSION . filemtime( $fichero ) . filesize( $fichero ) ), 0, 10 ) . '.css';
	$copia  = $sube['basedir'] . '/gabinete-estilo/' . $nombre;
	if ( ! file_exists( $copia ) ) {
		$css = gabinete_estilo_css( (string) file_get_contents( $fichero ) );
		$css = preg_replace( '~url\((["\']?)(?!["\']?(?:https?:|data:|/|#))~', 'url($1' . dirname( $ruta ) . '/', $css );
		if ( ! $css || ! wp_mkdir_p( dirname( $copia ) ) || ! file_put_contents( $copia, $css, LOCK_EX ) ) {
			return $url;
		}
	}
	return $sube['baseurl'] . '/gabinete-estilo/' . $nombre;
}

/** Traduce la página terminada: hojas enlazadas, bloques <style> y colores escritos en el propio texto. */
function gabinete_estilo_pagina( $html ) {
	if ( false === stripos( $html, '</head>' ) ) {
		return $html;
	}
	$salida = preg_replace_callback( '~<link\b[^>]*\bhref=(["\'])([^"\']+)\1[^>]*>~i', function ( $m ) {
		if ( false !== strpos( $m[2], 'fonts.googleapis.com/css' ) ) {
			return false !== strpos( $m[0], 'gabinete-letras' ) ? $m[0] : ''; // Las demás letras ya no se usan.
		}
		if ( preg_match( '~/uploads/(?:elementor/css/post-\d+|complianz/css/banner-[\w-]+)\.css~', $m[2] ) ) {
			return str_replace( $m[2], esc_url( gabinete_estilo_hoja( $m[2] ) ), $m[0] );
		}
		return $m[0];
	}, $html );
	$salida = preg_replace_callback( '~<style\b([^>]*)>(.*?)</style>~is', function ( $m ) {
		if ( false !== strpos( $m[2], '#gfl' ) || preg_match( '~id=["\'](?:global-styles|gabinete-estilo)~', $m[1] ) ) {
			return $m[0];
		}
		return '<style' . $m[1] . '>' . gabinete_estilo_css( $m[2], false !== strpos( $m[1], 'wpdevart' ) ) . '</style>';
	}, (string) $salida );
	$salida = preg_replace_callback( '~\sstyle=(["\'])(.*?)\1~is', function ( $m ) {
		$r = gabinete_estilo_css( 'x{' . $m[2] . '}' );
		return ' style=' . $m[1] . str_replace( '"' === $m[1] ? '"' : "'", '"' === $m[1] ? "'" : '"', substr( $r, 2, -1 ) ) . $m[1];
	}, (string) $salida );
	return $salida ? $salida : $html;
}

/** Fuera quedan el escritorio, el editor de Elementor, las fuentes RSS y las respuestas de datos. */
function gabinete_estilo_toca() {
	return ! is_admin() && ! is_feed() && ! is_robots() && ! wp_doing_ajax() && ! isset( $_GET['elementor-preview'] ) && ! is_customize_preview();
}

add_action( 'template_redirect', function () {
	if ( gabinete_estilo_toca() ) {
		ob_start( 'gabinete_estilo_pagina' );
	}
}, 1 );

add_action( 'wp_enqueue_scripts', function () {
	if ( gabinete_estilo_toca() ) {
		wp_dequeue_style( 'gabinete-ficha-letras' );
		wp_enqueue_style( 'gabinete-letras', 'https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=Cormorant+Garamond:ital,wght@0,500;0,700;1,500;1,700&family=Playfair+Display:ital,wght@0,600;1,600&display=swap', array(), null );
	}
}, 20 );

/** Página de una colección, su nombre corto y su frase. */
function gabinete_libreria_colecciones() {
	return array(
		'coleccion-limite-abisal'  => array( 'Límite Abisal', 'Horror cósmico y ficción extraña: las historias donde la razón encuentra su límite.' ),
		'coleccion-camara-sellada' => array( 'Cámara Sellada', 'Misterios clásicos, presencias inquietantes y secretos que esperan al otro lado de una puerta.' ),
		'coleccion-archivo-arcano' => array( 'Archivo Arcano', 'Antologías en tapa dura, ilustraciones y materiales de archivo para leer y conservar.' ),
		'coleccion-archivo-lupin'  => array( 'Archivo Lupin', 'Maurice Leblanc, el caballero ladrón y las aventuras de un misterio con mil disfraces.' ),
	);
}

/** Título corto y autor de un libro; si no está en el catálogo de fichas, lo que diga la tienda. */
function gabinete_libreria_datos( $producto ) {
	$f = get_post_meta( $producto->get_id(), 'gabinete_ficha', true );
	$f = is_array( $f ) ? $f : array();
	return array(
		'titulo' => empty( $f['titulo'] ) ? trim( explode( ':', $producto->get_name() )[0] ) : $f['titulo'],
		'autor'  => $f['autor'] ?? '',
		'libro'  => $f['libro'] ?? array(),
	);
}

function gabinete_libreria() {
	$salas = array();
	$nuevo = null;
	foreach ( gabinete_libreria_colecciones() as $slug => $c ) {
		$libros = wc_get_products( array( 'category' => array( $slug ), 'status' => 'publish', 'visibility' => 'catalog', 'limit' => -1, 'orderby' => 'date', 'order' => 'DESC' ) );
		if ( ! $libros ) {
			continue;
		}
		$salas[ $slug ] = array( $c[0], $c[1], $libros );
		foreach ( $libros as $l ) {
			$d = gabinete_libreria_datos( $l );
			if ( $d['libro'] && ( ! $nuevo || $l->get_date_created() > $nuevo[0]->get_date_created() ) ) {
				$nuevo = array( $l, $d );
			}
		}
	}
	$total = array_sum( array_map( function ( $s ) {
		return count( $s[2] );
	}, $salas ) );
	$n = 0;
	ob_start();
	?>
<div id="glb">
	<div class="glb-hero"><div class="glb-w glb-g">
		<div>
			<p class="glb-r">El Gabinete Negro</p>
			<h1>Librería</h1>
			<p class="glb-sub">Elige la puerta: la casa cerrada, el abismo, el objeto de archivo o el expediente imposible.</p>
			<nav class="glb-f" aria-label="Colecciones">
				<a href="#glb-libros" data-sala="" aria-current="true">Todas <b><?php echo (int) $total; ?></b></a>
				<?php foreach ( $salas as $slug => $s ) : ?>
				<a href="#<?php echo esc_attr( str_replace( 'coleccion-', '', $slug ) ); ?>" data-sala="<?php echo esc_attr( $slug ); ?>"><?php echo esc_html( $s[0] ); ?> <b><?php echo count( $s[2] ); ?></b></a>
				<?php endforeach; ?>
			</nav>
		</div>
		<?php if ( $nuevo && function_exists( 'gabinete_ficha_img' ) ) : ?>
		<a class="glb-n" href="<?php echo esc_url( $nuevo[0]->get_permalink() ); ?>">
			<?php echo gabinete_ficha_img( array( $nuevo[1]['libro'][0], $nuevo[1]['libro'][1], $nuevo[1]['libro'][2], $nuevo[1]['titulo'] . ', de ' . $nuevo[1]['autor'] ), '(max-width:760px) 1px, 250px', 'lazy' ); ?>
			<span><span class="glb-r">Recién llegado</span><strong><?php echo esc_html( $nuevo[1]['titulo'] ); ?></strong><em><?php echo esc_html( $nuevo[1]['autor'] ); ?></em></span>
		</a>
		<?php endif; ?>
	</div></div>
	<div id="glb-libros">
	<?php foreach ( $salas as $slug => $s ) : ?>
	<section class="glb-s" id="<?php echo esc_attr( str_replace( 'coleccion-', '', $slug ) ); ?>" data-sala="<?php echo esc_attr( $slug ); ?>"><div class="glb-w">
		<header>
			<div><h2><?php echo esc_html( $s[0] ); ?></h2><p><?php echo esc_html( $s[1] ); ?></p></div>
			<a href="<?php echo esc_url( gabinete_ficha_pagina( get_term_by( 'slug', $slug, 'product_cat' ) ) ); ?>">Conocer la colección</a>
		</header>
		<ul>
		<?php
		foreach ( $s[2] as $l ) {
			$d = gabinete_libreria_datos( $l );
			printf(
				'<li><a href="%s">%s<h3>%s</h3><p>%s</p><p class="glb-p">%s</p></a></li>',
				esc_url( $l->get_permalink() ),
				$l->get_image( 'medium_large', array( 'loading' => $n++ < 4 ? 'eager' : 'lazy', 'alt' => 'Portada de ' . $d['titulo'] . ( $d['autor'] ? ', de ' . $d['autor'] : '' ), 'sizes' => '(max-width:760px) 45vw, 260px' ) ),
				esc_html( $d['titulo'] ),
				esc_html( $d['autor'] ),
				'' === $l->get_price() ? '' : gabinete_ficha_euros( wc_get_price_to_display( $l ) )
			);
		}
		?>
		</ul>
	</div></section>
	<?php endforeach; ?>
	</div>
</div>
<script>
(function(){var f=[].slice.call(document.querySelectorAll('.glb-f a')),s=[].slice.call(document.querySelectorAll('.glb-s'));
function ver(a){f.forEach(function(x){if(x===a)x.setAttribute('aria-current','true');else x.removeAttribute('aria-current');});
s.forEach(function(x){x.hidden=!!a.dataset.sala&&x.dataset.sala!==a.dataset.sala;});}
f.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();ver(a);history.replaceState(null,'',a.dataset.sala?a.hash:location.pathname);});});
f.forEach(function(a){if(a.dataset.sala&&a.hash===location.hash){ver(a);window.scrollTo(0,0);}});})();
</script>
	<?php
	return ob_get_clean();
}

// La página «Librería» conserva su diseño antiguo en Elementor; aquí se cambia por el nuevo al mostrarla.
add_filter( 'elementor/frontend/the_content', function ( $contenido ) {
	if ( ! gabinete_estilo_toca() || ! is_page( 'libreria' ) || false === strpos( $contenido, 'data-elementor-id="' . get_queried_object_id() . '"' ) || ! function_exists( 'gabinete_ficha_euros' ) || ! function_exists( 'wc_get_products' ) ) {
		return $contenido;
	}
	return gabinete_libreria();
}, 99 );

// Categorías de la tienda y búsquedas de producto: título corto y autor, como en la librería.
add_action( 'wp', function () {
	if ( gabinete_estilo_toca() && function_exists( 'woocommerce_template_loop_product_title' ) ) {
		remove_action( 'woocommerce_shop_loop_item_title', 'woocommerce_template_loop_product_title', 10 );
		add_action( 'woocommerce_shop_loop_item_title', function () {
			global $product;
			$d = gabinete_libreria_datos( $product );
			echo '<h2 class="woocommerce-loop-product__title">' . esc_html( $d['titulo'] ) . '</h2><p class="glb-autor">' . esc_html( $d['autor'] ) . '</p>';
		}, 10 );
		add_filter( 'single_product_archive_thumbnail_size', function () {
			return 'medium_large'; // La miniatura normal sale borrosa a este tamaño.
		} );
		add_filter( 'woocommerce_loop_add_to_cart_link', function ( $boton ) {
			// El botón iba dentro del enlace del libro y lo rompía: el título no se podía pulsar. La compra está en la ficha.
			return is_product_taxonomy() || is_shop() || is_search() ? '' : $boton;
		} );
		add_filter( 'wc_price_args', function ( $args ) {
			return array_merge( $args, array( 'decimal_separator' => ',', 'thousand_separator' => '.', 'price_format' => '%2$s&nbsp;%1$s' ) );
		} );
	}
} );

add_action( 'wp_head', function () {
	if ( ! gabinete_estilo_toca() ) {
		return;
	}
	?>
<style id="gabinete-estilo">
:root{--gn-n:#0B0B0B;--gn-o:#C9A24B;--gn-v:#0F3D2E;--gn-vo:#0A1F19;--gn-c:#EFE6D2;--gn-c2:#BDB5A3;--gn-l:rgba(201,162,75,.3);--gn-t:"Playfair Display",Georgia,serif;--gn-r:Cinzel,Georgia,serif;--gn-x:"Cormorant Garamond",Georgia,serif}
body{background:var(--gn-n);color:var(--gn-c);font-family:var(--gn-x)!important;font-weight:500}
body :is(input,textarea,select){font-family:var(--gn-x)!important;font-size:19px}
body :is(button,input[type=submit],.button,.elementor-button,.elementskit-btn,.wp-block-button__link,.wp-element-button){font-family:var(--gn-r)!important}
.elementor-widget-text-editor{font-size:20px;line-height:1.5}
:is(.page-id-1451,.page-id-1452,.page-id-1453,.page-id-1454) h1.elementor-heading-title{font-size:42px!important;color:var(--gn-c)!important;margin-bottom:12px}
/* Cabecera y pie */
.ekit-template-content-header .ekit-menu-nav-link{font-family:var(--gn-r)!important;font-weight:500!important;font-size:13px!important}
.ekit-template-content-header .elementskit-dropdown{background:var(--gn-vo)!important;min-width:290px}
.ekit-template-content-header .elementskit-dropdown a{color:var(--gn-c)}
@media(max-width:1024px){.ekit-template-content-header .elementskit-menu-container{background:var(--gn-vo)!important}
.ekit-template-content-header .elementskit-menu-container .ekit-menu-nav-link:not(.active){color:var(--gn-c)!important}
.ekit-template-content-header :is(.elementskit-menu-close,.elementskit-submenu-indicator){color:var(--gn-o)!important;border-color:var(--gn-l)!important}
.ekit-template-content-header .elementskit-dropdown{border:0!important}}
@media(max-width:760px){.page-id-1453 table{display:block;overflow-x:auto}}
.ekit-template-content-footer .elementor>.e-con{background-color:var(--gn-vo)!important;border-top:1px solid var(--gn-l)}
.ekit-template-content-footer :is(p,a,span){font-family:var(--gn-x)!important;font-size:18px!important;font-weight:500!important;line-height:1.45!important}
.ekit-template-content-footer .elementor-element-12d93164 p{font:600 32px/1.25 var(--gn-t)!important;max-width:11em}
/* Páginas del tema: entradas, búsqueda, carrito y tienda */
:root:root body :is(.wpdevart-main-container,.wpdevart-woo-container) :is(h1,h2,h3,h4,h5,h6),:root:root body .wpdevart-posts-list-title a,:root:root body .wc-block-grid__product-title,h1.post-banner__title,h1.search-banner__title,h1.page-banner__title,.wpdevart-container-woo-title h1{font-family:var(--gn-t)!important;font-weight:600!important;text-transform:none!important;letter-spacing:normal!important;color:var(--gn-c)!important;line-height:1.25!important}
.wc-block-grid__product-title{font-size:20px!important}
.wc-block-grid__product-add-to-cart{display:none}
.wpdevart-woo-container{background:var(--gn-n)}
.wpdevart-woo-container p{font-family:var(--gn-x)}
.woocommerce .quantity .qty{background:transparent!important;color:var(--gn-c)!important;border:1px solid var(--gn-l)!important}
/* Carrito y pago */
:root:root body :is(.wc-block-cart,.wc-block-checkout) :is(input:not([type=checkbox],[type=radio]),select,textarea,.wc-blocks-components-select__container){background-color:#151512!important;color:var(--gn-c)!important;border-color:var(--gn-l)!important}
:root:root body :is(.wc-block-cart,.wc-block-checkout) :is(.wc-block-components-text-input,.wc-blocks-components-select,.wc-block-components-combobox) label{color:var(--gn-c2)!important}
:root:root body .wc-blocks-components-select__expand{fill:var(--gn-o)!important}
:is(.wc-block-cart,.wc-block-checkout) :is(.wc-block-components-totals-item,.wc-block-components-formatted-money-amount,.wc-block-components-checkbox__label,.wc-block-components-radio-control__label,.wc-block-components-product-name,.wc-block-components-address-form__address_2-toggle){font-size:18px!important}
/* Rejilla de la tienda */
.woocommerce ul.products:not(#glb ul){display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:40px 30px!important}
.woocommerce ul.products::before,.woocommerce ul.products::after{display:none!important}
.woocommerce ul.products li.product:not(#glb li){width:auto!important;margin:0!important;padding:0!important;float:none!important;background:none!important;box-shadow:none!important;border:0!important;text-align:left!important}
.woocommerce ul.products li.product .button{display:none!important}
.woocommerce ul.products li.product .productslistimage{margin:0!important}
.woocommerce ul.products li.product img{width:100%!important;aspect-ratio:2/3;object-fit:cover;margin:0!important;border-radius:0!important}
.woocommerce ul.products li.product a .woocommerce-loop-product__title{color:var(--gn-c)!important;font-size:20px!important;padding:0!important;margin:14px 0 2px!important;text-align:left!important}
.woocommerce ul.products li.product .glb-autor{font-size:19px!important;line-height:1.3!important;color:var(--gn-c2)!important;margin:0!important;text-align:left!important}
.woocommerce ul.products li.product .price{font:700 19px/1.4 var(--gn-x)!important;color:var(--gn-o)!important;text-align:left!important;margin:0!important}
/* Librería */
#glb{background:var(--gn-n);color:var(--gn-c);font:500 21px/1.45 var(--gn-x);width:100%}
#glb *{box-sizing:border-box}
#glb :is(h1,h2,h3,p,ul,li,a){margin:0;padding:0;color:inherit;text-decoration:none;list-style:none;letter-spacing:normal;text-transform:none}
#glb a:focus-visible{outline:2px solid var(--gn-c);outline-offset:4px}
#glb .glb-w{max-width:1160px;margin:0 auto;padding:0 28px}
#glb .glb-hero{background:radial-gradient(ellipse at 78% 55%,var(--gn-v),transparent 52%);border-bottom:1px solid var(--gn-l)}
#glb .glb-g{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:56px;align-items:center;padding-top:52px;padding-bottom:52px}
#glb .glb-r{font:500 13px/1.5 var(--gn-r);letter-spacing:.14em;text-transform:uppercase;color:var(--gn-o)}
#glb h1{font:600 60px/1.08 var(--gn-t);margin:12px 0 16px}
#glb .glb-sub{font-size:23px;max-width:27em}
#glb .glb-f{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
#glb .glb-f a{border:1px solid var(--gn-l);padding:11px 18px;font-size:19px;line-height:1.4;transition:border-color .2s}
#glb .glb-f b{color:var(--gn-o);font-weight:700;margin-left:6px}
#glb .glb-f a:hover{border-color:var(--gn-o)}
#glb .glb-f a[aria-current]{background:var(--gn-o);border-color:var(--gn-o);color:var(--gn-n)}
#glb .glb-f a[aria-current] b{color:inherit}
#glb .glb-n{display:grid;grid-template-columns:minmax(0,230px) minmax(0,1fr);gap:26px;align-items:center}
#glb .glb-n img{display:block;width:100%;height:auto}
#glb .glb-n strong{display:block;font:600 27px/1.2 var(--gn-t);margin:8px 0 6px}
#glb .glb-n em{font-style:italic;color:var(--gn-o)}
#glb .glb-n:hover strong,#glb li a:hover h3{color:var(--gn-o)}
#glb .glb-s{padding:58px 0;scroll-margin-top:20px}
#glb .glb-s+.glb-s{border-top:1px solid var(--gn-l)}
#glb .glb-s[hidden]{display:none}
#glb header{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;margin-bottom:32px;background:none;position:static}
#glb h2{font:600 36px/1.2 var(--gn-t);margin-bottom:6px}
#glb header p{color:var(--gn-c2)}
#glb header a{white-space:nowrap;border-bottom:1px solid var(--gn-o);color:var(--gn-o)}
#glb header a:hover{color:var(--gn-c);border-color:var(--gn-c)}
#glb ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:44px 30px}
#glb li a{display:block}
#glb li img{display:block;width:100%;height:auto;aspect-ratio:2/3;object-fit:cover;border-radius:0}
#glb h3{font:600 20px/1.25 var(--gn-t);margin:15px 0 3px;transition:color .2s}
#glb li p{color:var(--gn-c2);font-size:19px;line-height:1.3}
#glb li .glb-p{color:var(--gn-o);font-weight:700;margin-top:3px}
@media(max-width:1000px){#glb ul,.woocommerce ul.products:not(#glb ul){grid-template-columns:repeat(3,minmax(0,1fr))!important}#glb .glb-g{gap:32px}#glb h1{font-size:46px}#glb .glb-n{grid-template-columns:minmax(0,1fr);justify-items:center;text-align:center}#glb .glb-n img{max-width:200px}}
@media(max-width:760px){#glb{font-size:20px}#glb .glb-w{padding-left:20px;padding-right:20px}
#glb .glb-hero{background:radial-gradient(ellipse at 50% 0,var(--gn-v),transparent 75%)}
#glb .glb-g{grid-template-columns:minmax(0,1fr);padding-top:32px;padding-bottom:32px}#glb .glb-n{display:none}
#glb h1{font-size:42px}#glb h2{font-size:30px}#glb .glb-sub{font-size:21px}
#glb .glb-f{gap:10px;margin-top:22px}#glb .glb-f a{padding:10px 14px;font-size:18px}
#glb .glb-s{padding:42px 0}#glb header{display:block;margin-bottom:24px}#glb header a{display:inline-block;margin-top:10px}
#glb ul,.woocommerce ul.products:not(#glb ul){grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:30px 16px!important}#glb h3{font-size:18px;margin-top:12px}#glb li p{font-size:18px}}
</style>
	<?php
}, 999 );
