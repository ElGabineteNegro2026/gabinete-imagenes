<?php
/**
 * Gabinete · portada del blog «Los archivos del Gabinete».
 * Shortcode [gabinete_archivo]: entrada destacada + rejilla con título completo, fecha en español,
 * categoría, tiempo de lectura y extracto; filtro por categorías. Estilos propios (prefijo .gn-ar).
 * Instalar en Code Snippets → Añadir nuevo → pegar SIN la línea «<?php» → «Ejecutar en todas partes» → Guardar y activar.
 */
add_shortcode( 'gabinete_archivo', function ( $atts ) {
	$atts = shortcode_atts( array( 'por_pagina' => 13 ), $atts );
	$pag  = max( 1, absint( isset( $_GET['pagina'] ) ? $_GET['pagina'] : 1 ) );
	$cat  = isset( $_GET['seccion'] ) ? sanitize_title( wp_unslash( $_GET['seccion'] ) ) : '';
	$args = array(
		'post_type'           => 'post',
		'post_status'         => 'publish',
		'posts_per_page'      => absint( $atts['por_pagina'] ),
		'paged'               => $pag,
		'ignore_sticky_posts' => true,
	);
	if ( $cat ) {
		$args['category_name'] = $cat;
	}
	$q    = new WP_Query( $args );
	$base = get_permalink();

	ob_start();
	?>
<style>
.gn-ar{--oro:#C4BF60;--crema:#F2F0E7;--gris:#CECEC3;--verde:#0C1F1A;color:var(--gris)}
.gn-ar a{text-decoration:none}
.gn-ar-filtros{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 36px}
.gn-ar-filtros a{border:1px solid rgba(196,191,96,.5);color:var(--oro);padding:8px 14px;font-size:12px;letter-spacing:2px;text-transform:uppercase}
.gn-ar-filtros a.on,.gn-ar-filtros a:hover{background:var(--oro);color:#080D0C}
.gn-ar-meta{font-size:12px;letter-spacing:2px;text-transform:uppercase;color:var(--oro);margin:0 0 10px}
.gn-ar-tit{color:var(--crema);font-family:"Roboto Slab",Georgia,serif;font-weight:400;line-height:1.2;margin:0 0 12px}
.gn-ar-tit a{color:var(--crema)}
.gn-ar-tit a:hover{color:var(--oro)}
.gn-ar-ext{margin:0 0 16px;line-height:1.6}
.gn-ar-mas{color:var(--oro);font-size:13px;letter-spacing:2px;text-transform:uppercase}
.gn-ar-img{display:block;overflow:hidden;background:#080D0C}
.gn-ar-img img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .6s}
.gn-ar-img:hover img{transform:scale(1.03)}
.gn-ar-dest{display:grid;grid-template-columns:1.35fr 1fr;gap:40px;align-items:center;padding:0 0 48px;margin:0 0 48px;border-bottom:1px solid rgba(196,191,96,.3)}
.gn-ar-dest .gn-ar-img{aspect-ratio:16/9}
.gn-ar-dest .gn-ar-tit{font-size:36px}
.gn-ar-rej{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:40px 32px}
.gn-ar-tarj .gn-ar-img{aspect-ratio:16/9;margin:0 0 18px}
.gn-ar-tarj .gn-ar-tit{font-size:22px}
.gn-ar-pag{display:flex;justify-content:space-between;margin:48px 0 0}
.gn-ar-pag a{color:var(--oro);letter-spacing:2px;text-transform:uppercase;font-size:13px}
@media (max-width:820px){.gn-ar-filtros{flex-wrap:nowrap;overflow-x:auto;margin:0 0 28px;padding-bottom:6px}.gn-ar-filtros a{white-space:nowrap}.gn-ar-dest{grid-template-columns:1fr;gap:20px}.gn-ar-dest .gn-ar-tit{font-size:28px}.gn-ar-rej{grid-template-columns:1fr}}
</style>
<div class="gn-ar">
	<nav class="gn-ar-filtros" aria-label="Secciones del blog">
		<a href="<?php echo esc_url( $base ); ?>" class="<?php echo $cat ? '' : 'on'; ?>">Todo el archivo</a>
		<?php
		foreach ( get_categories( array( 'hide_empty' => true ) ) as $c ) {
			printf(
				'<a href="%s" class="%s">%s</a>',
				esc_url( add_query_arg( 'seccion', $c->slug, $base ) ),
				$cat === $c->slug ? 'on' : '',
				esc_html( $c->name )
			);
		}
		?>
	</nav>
	<?php
	$i = 0;
	if ( ! $q->have_posts() ) {
		echo '<p>Todavía no hay expedientes en esta sección.</p>';
	}
	while ( $q->have_posts() ) {
		$q->the_post();
		$id      = get_the_ID();
		$cats    = get_the_category( $id );
		$seccion = $cats ? $cats[0]->name : '';
		$minutos = max( 1, (int) ceil( count( preg_split( '/\s+/u', trim( wp_strip_all_tags( get_post_field( 'post_content', $id ) ) ) ) ) / 200 ) );
		$meta    = esc_html( trim( $seccion . ' · ' . get_the_date( 'j \d\e F \d\e Y', $id ) . ' · ' . $minutos . ' min de lectura', ' ·' ) );
		$img     = get_the_post_thumbnail( $id, 'large', array( 'loading' => $i ? 'lazy' : 'eager' ) );
		$enlace  = esc_url( get_permalink( $id ) );
		$titulo  = esc_html( get_the_title( $id ) );
		$ext     = esc_html( wp_trim_words( get_the_excerpt( $id ), 32, '…' ) );
		$dest    = ( 0 === $i && 1 === $pag && ! $cat );
		if ( 1 === $i || ( 0 === $i && ! $dest ) ) {
			echo '<div class="gn-ar-rej">';
		}
		printf(
			'<article class="%1$s"><a class="gn-ar-img" href="%2$s" tabindex="-1" aria-hidden="true">%3$s</a><div><p class="gn-ar-meta">%4$s</p><h%5$s class="gn-ar-tit"><a href="%2$s">%6$s</a></h%5$s><p class="gn-ar-ext">%7$s</p><a class="gn-ar-mas" href="%2$s">Abrir el expediente →</a></div></article>',
			$dest ? 'gn-ar-dest' : 'gn-ar-tarj',
			$enlace,
			$img,
			$meta,
			$dest ? '2' : '3',
			$titulo,
			$ext
		);
		$i++;
	}
	if ( $i > 1 || ( 1 === $i && ! ( 1 === $pag && ! $cat ) ) ) {
		echo '</div>';
	}
	if ( $q->max_num_pages > 1 ) {
		echo '<nav class="gn-ar-pag">';
		echo $pag > 1 ? '<a href="' . esc_url( add_query_arg( array( 'pagina' => $pag - 1, 'seccion' => $cat ?: null ), $base ) ) . '">← Más recientes</a>' : '<span></span>';
		echo $pag < $q->max_num_pages ? '<a href="' . esc_url( add_query_arg( array( 'pagina' => $pag + 1, 'seccion' => $cat ?: null ), $base ) ) . '">Más antiguos →</a>' : '<span></span>';
		echo '</nav>';
	}
	wp_reset_postdata();
	?>
</div>
	<?php
	return ob_get_clean();
} );
