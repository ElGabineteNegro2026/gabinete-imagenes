<?php
/**
 * El Gabinete Negro · Ficha de libro nueva (fase de prueba).
 *
 * Cambia el diseño de la ficha SOLO en los productos que figuran en gabinete_fichas(). Ahora mismo, uno:
 * El fantasma de la Ópera (1503). Las demás fichas no cambian y el producto de WooCommerce tampoco se toca:
 * precio, enlace de Amazon y portadas se leen de la tienda; los textos de la ficha están aquí.
 *
 * Instalación: Code Snippets → Añadir nuevo → pegar este código (sin la primera línea «<?php») →
 * «Ejecutar en todas partes» → Guardar y activar. Para volver a la ficha anterior, desactivar el fragmento.
 * Al activarlo se copian una sola vez las imágenes de la ficha a la biblioteca de medios.
 *
 * Para añadir otro libro: copiar el bloque de 1503 en gabinete_fichas() con el ID del nuevo producto.
 * Diseño: web/propuestas/ficha-libro_2026-12-27/ (aprobado como base por el responsable, 27-12-2026).
 */

function gabinete_fichas() {
	$img = 'https://raw.githubusercontent.com/ElGabineteNegro2026/gabinete-imagenes/ff7a04a20b00ef69f1fe6ed72ce441086d7a4ded/web/fichas/img/';
	return array(
		1503 => array(
			'titulo'    => 'El fantasma de&nbsp;la&nbsp;Ópera',
			'autor'     => 'Gaston Leroux',
			'subtitulo' => 'Con las ilustraciones originales de André Castaigne',
			'coleccion' => 'Archivo Arcano',
			'enlace'    => '/coleccion-archivo-arcano/',
			'volumen'   => 'VIII',
			'formato'   => 'Tapa dura, 348 páginas',
			'sinopsis'  => 'En los sótanos de la Ópera de París vive alguien que reserva siempre el mismo palco, cobra un sueldo y no perdona una negativa. Los tramoyistas lo llaman el fantasma. Christine Daaé, que ha aprendido a cantar con él sin verlo, lo llama el Ángel de la Música.',
			// Imágenes: dirección, ancho, alto y texto alternativo.
			'libro'     => array( $img . 'el-fantasma-de-la-opera_libro-3d.webp', 1018, 1369, 'El fantasma de la Ópera, de Gaston Leroux, en tapa dura: un hombre con máscara, capa y un farol rojo en los sótanos del teatro' ),
			'laminas'   => array(
				array( $img . 'el-fantasma-de-la-opera_lamina-muerte-roja.jpg', 900, 1383, 'Lámina de André Castaigne: la Muerte Roja baja la gran escalinata de la Ópera en pleno baile de máscaras' ),
				array( $img . 'el-fantasma-de-la-opera_lamina-lira-de-apolo.jpg', 900, 1240, 'Lámina de André Castaigne: Christine y Raoul en el tejado de la Ópera, espiados desde la estatua de Apolo' ),
			),
			'dentro'    => 'André Castaigne puso imagen a la novela para su edición estadounidense de 1911: la Muerte Roja en la escalinata, en pleno baile de máscaras; Christine y Raoul en el tejado, bajo la lira de Apolo. Esta edición recupera sus cinco láminas, en blanco y negro y a página completa.',
			'texto_tit' => 'Una investigación, no un cuento',
			'texto'     => '<p>Leroux era periodista, y se nota. Publicó la novela por entregas en el diario <em>Le Gaulois</em>, entre septiembre de 1909 y enero de 1910, y la armó como un caso: con testigos, papeles y un narrador convencido de que el fantasma existió.</p><p>Parte de su escenario es real. Bajo el edificio hay de verdad una gran cisterna, que en el libro se convierte en el lago de Erik.</p>',
			'datos'     => array(
				'Colección'  => 'Archivo Arcano, VIII',
				'Formato'    => 'Tapa dura',
				'Páginas'    => '348',
				'Incluye'    => 'Prólogo y apéndice',
				'Traducción' => 'El Gabinete Negro',
				'ISBN'       => '9798155640530',
			),
			// Producto => autor (el título, la portada y el precio salen de la tienda).
			'mas'       => array(
				1435 => 'H. G. Wells',
				572  => 'Antología',
				1349 => 'Antología',
				1402 => 'Antología',
			),
		),
	);
}

/** Datos de la ficha que se está viendo, o null si ese producto no usa el diseño nuevo. */
function gabinete_ficha_actual() {
	if ( ! function_exists( 'is_product' ) || ! is_product() ) {
		return null;
	}
	$fichas = gabinete_fichas();
	$id     = get_queried_object_id();
	return isset( $fichas[ $id ] ) ? $fichas[ $id ] : null;
}

function gabinete_ficha_precio( $producto ) {
	return number_format( (float) wc_get_price_to_display( $producto ), 2, ',', '.' ) . '&nbsp;€';
}

/** Imagen de la ficha: la copia de la biblioteca de medios si ya existe; si no, la original. */
function gabinete_ficha_img( $img, $sizes, $carga ) {
	$copias = get_option( 'gabinete_ficha_imagenes', array() );
	$id     = isset( $copias[ $img[0] ] ) ? (int) $copias[ $img[0] ] : 0;
	$attr   = array( 'alt' => $img[3], 'sizes' => $sizes, 'loading' => $carga, 'decoding' => 'async' );
	if ( 'eager' === $carga ) {
		$attr['fetchpriority'] = 'high';
	}
	$html = $id ? wp_get_attachment_image( $id, 'full', false, $attr ) : '';
	if ( $html ) {
		return $html;
	}
	return sprintf( '<img src="%s" width="%d" height="%d" alt="%s" loading="%s" decoding="async">', esc_url( $img[0] ), $img[1], $img[2], esc_attr( $img[3] ), esc_attr( $carga ) );
}

// Copia las imágenes de las fichas a la biblioteca de medios (una sola vez, desde el escritorio de WordPress).
add_action( 'admin_init', function () {
	if ( wp_doing_ajax() || ! current_user_can( 'upload_files' ) || get_transient( 'gabinete_ficha_copiando' ) ) {
		return;
	}
	$copias     = get_option( 'gabinete_ficha_imagenes', array() );
	$pendientes = array();
	foreach ( gabinete_fichas() as $producto => $f ) {
		foreach ( array_merge( array( $f['libro'] ), $f['laminas'] ) as $img ) {
			if ( empty( $copias[ $img[0] ] ) ) {
				$pendientes[] = array( $img, $producto );
			}
		}
	}
	if ( ! $pendientes ) {
		return;
	}
	set_transient( 'gabinete_ficha_copiando', 1, 10 * MINUTE_IN_SECONDS ); // Si algo falla, no se reintenta hasta pasados 10 minutos.
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';
	foreach ( $pendientes as $p ) {
		$id = media_sideload_image( $p[0][0], $p[1], null, 'id' );
		if ( ! is_wp_error( $id ) ) {
			update_post_meta( $id, '_wp_attachment_image_alt', $p[0][3] );
			$copias[ $p[0][0] ] = $id;
			update_option( 'gabinete_ficha_imagenes', $copias );
		}
	}
} );

// En las fichas nuevas, cambia las piezas de WooCommerce por el diseño propio.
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

function gabinete_ficha_pintar() {
	global $product;
	$f = gabinete_ficha_actual();
	if ( ! $f || ! $product instanceof WC_Product ) {
		return;
	}
	$precio = gabinete_ficha_precio( $product );
	$amazon = $product->is_type( 'external' ) ? $product->get_product_url() : '';
	$boton  = $amazon ? '<a class="gfl-b" href="' . esc_url( $amazon ) . '" rel="nofollow noopener">Comprar en Amazon</a>' : '';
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
#gfl :is(h1,h2,h3,p,dl,dt,dd,a,small,em){margin:0!important;padding:0!important;color:inherit!important;font:inherit!important;letter-spacing:normal!important;text-transform:none!important;text-align:inherit!important;text-decoration:none!important;border:0!important;background:none!important}
#gfl em{font-style:italic!important}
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
.gfl-compra{margin-top:28px;border-top:1px solid var(--l);padding-top:24px;display:flex;align-items:center;gap:26px}
#gfl .gfl-precio{font:600 34px/1.3 "Playfair Display",Georgia,serif!important;white-space:nowrap!important}
#gfl .gfl-precio small{display:block!important;font:500 18px/1.4 "Cormorant Garamond",Georgia,serif!important;color:var(--c2)!important}
#gfl .gfl-b{display:block!important;background:var(--o)!important;color:var(--n)!important;font:700 16px/1.4 Cinzel,Georgia,serif!important;padding:19px 34px!important;text-align:center!important;transition:background .2s!important}
#gfl .gfl-b:hover{background:#dcb966!important;color:var(--n)!important}
#gfl a:focus-visible{outline:2px solid var(--c)!important;outline-offset:3px!important}
#gfl .gfl-nota{font-size:18px!important;color:var(--c2)!important;margin-top:14px!important}
.gfl-s{padding:64px 0;border-top:1px solid var(--l)}
.gfl-lam{background:var(--vo)}
.gfl-lams{display:grid;grid-template-columns:4fr 4fr 5fr;gap:48px;align-items:center}
#gfl .gfl-lams img{border:1px solid var(--l)!important;width:100%!important;height:480px!important;object-fit:cover!important;object-position:50% 70%!important}
.gfl-d{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:72px}
#gfl .gfl-d p+p{margin-top:16px!important}
#gfl dl{display:grid!important;grid-template-columns:auto 1fr!important;font-size:20px!important;align-content:start!important}
#gfl :is(dt,dd){padding:9px 0!important;border-bottom:1px solid var(--l)!important}
#gfl dt{color:var(--o)!important;padding-right:24px!important}
.gfl-rel{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px}
#gfl .gfl-rel img{width:100%!important;aspect-ratio:2/3!important;object-fit:cover!important}
#gfl .gfl-rel h3{font:600 20px/1.25 "Playfair Display",Georgia,serif!important;margin:16px 0 4px!important}
#gfl .gfl-rel p{color:var(--c2)!important;font-size:19px!important;line-height:1.3!important}
.gfl-fija{display:none}
/* Pestaña de cookies: en el móvil, por encima de la barra de compra */
@media(max-width:760px){.gabinete-ficha #cmplz-manage-consent .cmplz-manage-consent{animation:none!important;bottom:74px!important}}
/* Pie de página: mismos colores y letras, solo en esta ficha */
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
.gfl-lams{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.gfl-lams div{grid-column:1/-1;order:-1}
#gfl .gfl-lams img{height:250px!important}
.gfl-d{grid-template-columns:minmax(0,1fr);gap:40px}
.gfl-rel{grid-template-columns:repeat(2,minmax(0,1fr));gap:26px 16px}#gfl .gfl-rel h3{font-size:18px!important}
.gfl-fija{display:flex;position:fixed;z-index:900;bottom:0;left:0;right:0;background:var(--n);border-top:1px solid var(--o);padding:11px 16px calc(11px + env(safe-area-inset-bottom));justify-content:space-between;align-items:center;gap:14px}
#gfl .gfl-fija .gfl-precio{font-size:23px!important}#gfl .gfl-fija .gfl-b{font-size:14px!important;padding:15px 18px!important}
.gabinete-ficha .ekit-template-content-footer{padding-bottom:76px;background:var(--vo)}}
</style>
<div class="gfl" id="gfl">
	<div class="gfl-hero"><div class="gfl-w">
		<p class="gfl-miga"><a href="<?php echo esc_url( home_url( '/libreria/' ) ); ?>">Librería</a> / <a href="<?php echo esc_url( home_url( $f['enlace'] ) ); ?>"><?php echo esc_html( $f['coleccion'] ); ?></a></p>
		<div class="gfl-g">
			<div class="gfl-lib"><?php echo gabinete_ficha_img( $f['libro'], '(max-width:760px) 230px, 400px', 'eager' ); ?></div>
			<div>
				<p class="gfl-r"><?php echo esc_html( $f['coleccion'] . ', volumen ' . $f['volumen'] ); ?></p>
				<h1><?php echo wp_kses_post( $f['titulo'] ); ?></h1>
				<p class="gfl-au"><?php echo esc_html( $f['autor'] ); ?></p>
				<p class="gfl-sub"><?php echo esc_html( $f['subtitulo'] ); ?></p>
				<p class="gfl-sin"><?php echo esc_html( $f['sinopsis'] ); ?></p>
				<div class="gfl-compra">
					<p class="gfl-precio"><?php echo $precio; ?><small><?php echo esc_html( $f['formato'] ); ?></small></p>
					<?php echo $boton; ?>
				</div>
				<?php if ( $boton ) : ?><p class="gfl-nota">La compra y el envío los gestiona Amazon.</p><?php endif; ?>
			</div>
		</div>
	</div></div>
	<section class="gfl-s gfl-lam"><div class="gfl-w gfl-lams">
		<?php
		foreach ( $f['laminas'] as $lamina ) {
			echo gabinete_ficha_img( $lamina, '(max-width:760px) 50vw, 340px', 'lazy' );
		}
		?>
		<div><h2>El libro por dentro</h2><p><?php echo esc_html( $f['dentro'] ); ?></p></div>
	</div></section>
	<section class="gfl-s"><div class="gfl-w gfl-d">
		<div><h2><?php echo esc_html( $f['texto_tit'] ); ?></h2><?php echo wp_kses_post( $f['texto'] ); ?></div>
		<dl><?php foreach ( $f['datos'] as $dato => $valor ) : ?><dt><?php echo esc_html( $dato ); ?></dt><dd><?php echo esc_html( $valor ); ?></dd><?php endforeach; ?></dl>
	</div></section>
	<section class="gfl-s"><div class="gfl-w">
		<h2>Más piezas de <?php echo esc_html( $f['coleccion'] ); ?></h2>
		<div class="gfl-rel">
		<?php
		foreach ( $f['mas'] as $id => $autor ) {
			$otro = wc_get_product( $id );
			if ( ! $otro || 'publish' !== $otro->get_status() ) {
				continue;
			}
			printf(
				'<a href="%s">%s<h3>%s</h3><p>%s<br>%s</p></a>',
				esc_url( $otro->get_permalink() ),
				$otro->get_image( 'medium_large', array( 'loading' => 'lazy', 'alt' => '', 'sizes' => '(max-width:760px) 50vw, 260px' ) ),
				esc_html( trim( explode( ':', $otro->get_name() )[0] ) ),
				esc_html( $autor ),
				gabinete_ficha_precio( $otro )
			);
		}
		?>
		</div>
	</div></section>
	<?php if ( $boton ) : ?>
	<div class="gfl-fija"><p class="gfl-precio"><?php echo $precio; ?></p><?php echo $boton; ?></div>
	<?php endif; ?>
</div>
	<?php
}
