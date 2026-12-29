<?php
/**
 * El Gabinete Negro · Velocidad de carga (acción 8 de la auditoría SEO del 28-12-2026).
 *
 * Trabaja sobre la página ya terminada, después de «Estilo de la web y librería», y no cambia ni el diseño ni el contenido:
 * 1. Junta las ~45 hojas y bloques de estilo de la cabecera en un solo fichero, en el mismo orden (uploads/gabinete-velocidad/).
 *    La página lleva dentro solo las reglas que puede usar y se ve al momento; el fichero entero llega al terminar la carga (o al primer toque) y las sustituye.
 * 2. Sirve las letras desde la propia web en lugar de pedirlas a Google (web/fuentes/, licencia OFL).
 * 3. Lleva jQuery y compañía al final de la página, justo antes del primer script que los necesita.
 * 4. Pide cuanto antes la imagen de fondo de la primera sección y, en el móvil, en un tamaño menor.
 * 5. Las portadas que quedan más abajo se piden al llegar a ellas y del tamaño en que se ven.
 *
 * Si algo no encaja (una hoja que no se puede leer, un script a mitad de página…), ese paso se salta y la página sale como siempre.
 * No actúa en carrito, pago y cuenta, ni para quien tiene la sesión iniciada.
 * Instalación: Code Snippets → pegar este código sin la primera línea «<?php» → «Ejecutar en todas partes» → Guardar; entrar una
 * vez en el escritorio (copia las letras) y vaciar LiteSpeed y la CDN. Para volver atrás, desactivarlo y vaciar las cachés.
 */

if ( ! defined( 'GABINETE_VELOCIDAD_LETRAS' ) ) {
	define( 'GABINETE_VELOCIDAD_LETRAS', '54e9836c4cd15632690c0dbf49e34eb5cdd8f1e7' ); // Commit de gabinete-imagenes del que se copian las letras.
}

if ( ! defined( 'GABINETE_VELOCIDAD_PRUEBA' ) ) {
	define( 'GABINETE_VELOCIDAD_PRUEBA', false ); // En prueba solo actúa en las direcciones con ?velocidad=1; con false, en toda la web.
}

/** Carpeta propia dentro de uploads: ruta y dirección. */
function gabinete_velocidad_carpeta() {
	$sube = wp_get_upload_dir();
	return array( $sube['basedir'] . '/gabinete-velocidad', $sube['baseurl'] . '/gabinete-velocidad' );
}

/** Ruta en el disco de una dirección de la propia web, o '' si no es un fichero que se pueda leer. */
function gabinete_velocidad_ruta( $url ) {
	$url  = strtok( html_entity_decode( $url ), '?#' );
	$casa = home_url( '/' );
	if ( 0 !== strpos( $url, $casa ) || false !== strpos( $url, '..' ) || '.css' !== substr( $url, -4 ) ) {
		return '';
	}
	$ruta = ABSPATH . substr( $url, strlen( $casa ) );
	return is_readable( $ruta ) ? $ruta : '';
}

/** Quita comentarios y espacios sobrantes, sin tocar lo que va entre comillas. */
function gabinete_velocidad_encoge( $css ) {
	$r = preg_replace_callback( '~("(?:[^"\\\\]++|\\\\.)*+"|\'(?:[^\'\\\\]++|\\\\.)*+\')|/\*.*?\*/|\s++~s', function ( $m ) {
		return isset( $m[1] ) && '' !== $m[1] ? $m[1] : ' ';
	}, $css );
	return null === $r ? $css : trim( $r );
}

/** Contenido de una hoja enlazada con sus direcciones completas; false si no se puede juntar con las demás. */
function gabinete_velocidad_hoja( $url ) {
	list( $dir, $base ) = gabinete_velocidad_carpeta();
	if ( false !== strpos( $url, 'fonts.googleapis.com/css' ) ) {
		$css = is_readable( $dir . '/letras/letras.css' ) ? file_get_contents( $dir . '/letras/letras.css' ) : '';
		return $css ? preg_replace( '~url\((?=[\w-]+\.woff2)~', 'url(' . $base . '/letras/', $css ) : false;
	}
	$ruta = gabinete_velocidad_ruta( $url );
	if ( ! $ruta ) {
		return false;
	}
	$css     = preg_replace( '~^\xEF\xBB\xBF|@charset[^;]+;~i', '', (string) file_get_contents( $ruta ) );
	$carpeta = dirname( strtok( html_entity_decode( $url ), '?#' ) ) . '/';
	return preg_replace( '~url\(\s*(["\']?)(?!["\']?(?:[a-z][a-z0-9+.-]*:|//|/|#))~i', 'url($1' . $carpeta, $css );
}

/** Todos los estilos de la cabecera, en su orden, o '' si alguno no se puede juntar. Quita del HTML los que recoge. */
function gabinete_velocidad_estilos( &$cabeza ) {
	$todo  = '';
	$falla = false;
	$nueva = preg_replace_callback( '~<!--.*?-->|<noscript\b.*?</noscript>|<script\b.*?</script>|<style\b([^>]*)>(.*?)</style>|<link\b[^>]*\brel=["\']stylesheet["\'][^>]*>~is', function ( $m ) use ( &$todo, &$falla ) {
		$es_link = 0 === stripos( $m[0], '<link' );
		if ( $falla || ( ! $es_link && 0 !== stripos( $m[0], '<style' ) ) ) {
			return $m[0];
		}
		$atr = $es_link ? $m[0] : $m[1];
		$css = $es_link ? ( preg_match( '~\bhref=(["\'])(.*?)\1~i', $atr, $h ) ? gabinete_velocidad_hoja( $h[2] ) : false ) : $m[2];
		if ( false === $css || null === $css || preg_match( '~@import\b~i', $css ) || preg_match( '~\bonload=|\bdisabled\b~i', $atr ) ) {
			$falla = true;
			return $m[0];
		}
		$css = gabinete_velocidad_encoge( $css );
		// Una llave sin cerrar solo estropea su propia hoja; al juntarlas estropearía las siguientes.
		$limpio = preg_replace( '~"(?:[^"\\\\]++|\\\\.)*+"|\'(?:[^\'\\\\]++|\\\\.)*+\'~s', '', $css );
		$css   .= str_repeat( '}', max( 0, substr_count( $limpio, '{' ) - substr_count( $limpio, '}' ) ) );
		if ( preg_match( '~\bmedia=(["\'])(.*?)\1~i', $atr, $q ) && ! in_array( trim( $q[2] ), array( '', 'all' ), true ) ) {
			$css = '@media ' . html_entity_decode( $q[2] ) . '{' . $css . '}';
		}
		$marca = '' === $todo ? '<!--gabinete-velocidad-->' : '';
		if ( $es_link && preg_match( '~\bid=["\']cmplz-banner-~', $atr ) ) {
			// Complianz busca su hoja y, si no la ve, carga la original, con otros colores: queda a la vista, pero sin efecto.
			$marca .= preg_replace( '~\smedia=(["\']).*?\1~i', ' media="not all"', $m[0] );
		}
		$todo .= $css . "\n";
		return $marca;
	}, $cabeza );
	if ( $falla || null === $nueva || '' === $todo ) {
		return '';
	}
	$cabeza = $nueva;
	return $todo;
}

/** Nombres de clases e identificadores que aparecen en la página, más los que ponen los scripts nada más empezar. */
function gabinete_velocidad_nombres( $html ) {
	$hay = array_fill_keys( array( 'show', 'active', 'open', 'e-lazyloaded' ), 1 );
	preg_match_all( '~\b(?:class|id)=(?:"([^"]*)"|\'([^\']*)\')~i', $html, $m );
	foreach ( array_merge( $m[1], $m[2] ) as $lista ) {
		foreach ( preg_split( '~\s+~', html_entity_decode( $lista ), -1, PREG_SPLIT_NO_EMPTY ) as $n ) {
			$hay[ $n ] = 1;
		}
	}
	return $hay;
}

/** Fin del bloque que se abre en $p, saltando lo que va entre comillas. */
function gabinete_velocidad_cierre( $css, $p ) {
	$fin   = strlen( $css );
	$nivel = 0;
	while ( $p < $fin ) {
		$p += strcspn( $css, '{}"\'\\', $p );
		if ( $p >= $fin ) {
			break;
		}
		$c = $css[ $p ];
		if ( '\\' === $c ) {
			++$p;
		} elseif ( '"' === $c || "'" === $c ) {
			for ( ++$p; $p < $fin && $css[ $p ] !== $c; ++$p ) {
				$p += strcspn( $css, $c . '\\', $p );
				if ( $p >= $fin || $css[ $p ] === $c ) {
					break;
				}
				++$p;
			}
		} elseif ( '{' === $c ) {
			++$nivel;
		} elseif ( 0 === --$nivel ) {
			return $p;
		}
		++$p;
	}
	return $fin;
}

/** De una hoja, solo las reglas que pueden afectar a algo de la página. En la duda, la regla se queda. */
function gabinete_velocidad_criticos( $css, $hay ) {
	$sale = '';
	$p    = 0;
	$fin  = strlen( $css );
	while ( $p < $fin ) {
		$abre = $p + strcspn( $css, '{;', $p );
		if ( $abre >= $fin ) {
			break;
		}
		if ( ';' === $css[ $abre ] ) { // @layer a, b; y parecidas.
			$sale .= substr( $css, $p, $abre - $p + 1 );
			$p     = $abre + 1;
			continue;
		}
		$cierra = gabinete_velocidad_cierre( $css, $abre );
		$sel    = trim( substr( $css, $p, $abre - $p ) );
		$dentro = substr( $css, $abre + 1, $cierra - $abre - 1 );
		$p      = $cierra + 1;
		if ( '' !== $sel && '@' === $sel[0] ) {
			if ( preg_match( '~^@(?:media|supports|layer|container)\b~i', $sel ) ) {
				$dentro = preg_match( '~^@media\s+print\b[^,]*$~i', $sel ) ? '' : gabinete_velocidad_criticos( $dentro, $hay );
			}
			if ( '' !== trim( $dentro ) ) {
				$sale .= $sel . '{' . $dentro . '}';
			}
			continue;
		}
		if ( '' === trim( $dentro ) ) {
			continue;
		}
		$quedan = array();
		foreach ( preg_split( '~,(?![^()]*\))~', $sel ) as $uno ) {
			$mira = $uno;
			do {
				$mira = preg_replace( '~\([^()]*\)|\[[^\]]*\]~', '', $mira, -1, $n );
			} while ( $n );
			$vale = true;
			if ( false === strpos( $mira, '\\' ) && preg_match_all( '~[.#](-?[_a-zA-Z][\w-]*)~', $mira, $m ) ) {
				foreach ( $m[1] as $nombre ) {
					if ( ! isset( $hay[ $nombre ] ) && ! preg_match( '~^(?:cmplz-|e--ua-|elementor-device-)~', $nombre ) ) {
						$vale = false;
						break;
					}
				}
			}
			if ( $vale ) {
				$quedan[] = trim( $uno );
			}
		}
		if ( $quedan ) {
			$sale .= implode( ',', $quedan ) . '{' . trim( $dentro ) . '}';
		}
	}
	return $sale;
}

/** Guarda la hoja única y devuelve su dirección. El nombre depende del contenido, así que nunca se queda vieja. */
function gabinete_velocidad_guarda( $css ) {
	list( $dir, $base ) = gabinete_velocidad_carpeta();
	$nombre  = 'estilos-' . substr( md5( $css ), 0, 12 ) . '.css';
	$fichero = $dir . '/' . $nombre;
	if ( file_exists( $fichero ) ) {
		if ( filemtime( $fichero ) < time() - DAY_IN_SECONDS ) {
			touch( $fichero );
		}
	} else {
		$aparte = $fichero . '.' . uniqid();
		if ( ! wp_mkdir_p( $dir ) || strlen( $css ) !== file_put_contents( $aparte, $css ) || ! rename( $aparte, $fichero ) ) {
			return '';
		}
	}
	return $base . '/' . $nombre;
}

/** Imagen de fondo de la primera sección de Elementor: selector, dirección y versión de 1024 px. */
function gabinete_velocidad_fondo( $html, $css ) {
	// La cabecera y el pie también son de Elementor: solo vale el contenido de la propia página.
	if ( ! preg_match( '~data-elementor-id="' . (int) get_queried_object_id() . '".{0,600}?\belementor-element-([0-9a-f]{6,8})\b[^"]*\be-parent\b~s', $html, $m ) ) {
		return array();
	}
	$aguja = '.elementor-element-' . $m[1] . ':not(.elementor-motion-effects-element-type-background)';
	$p     = -1;
	$f     = array();
	while ( ! $f && false !== ( $p = strpos( $css, $aguja, $p + 1 ) ) ) {
		$abre   = strpos( $css, '{', $p );
		$cierra = strpos( $css, '}', $p );
		if ( $abre && $cierra > $abre && preg_match( '~background-image:\s*url\(["\']?([^"\')]+)~', substr( $css, $abre, $cierra - $abre ), $u ) ) {
			$ini = max( strrpos( substr( $css, 0, $p ), '}' ), strrpos( substr( $css, 0, $p ), '{' ) ) + 1;
			$f   = array( '', substr( $css, $ini, $abre - $ini ), $u[1] );
		}
	}
	if ( ! $f ) {
		return array();
	}
	$id    = attachment_url_to_postid( $f[2] );
	$chica = $id ? wp_get_attachment_image_url( $id, 'large' ) : '';
	return array( trim( $f[1] ), $f[2], $chica && $chica !== $f[2] ? $chica : '' );
}

/** jQuery y los scripts que bloquean la cabecera pasan a ir antes del primer script del cuerpo. */
function gabinete_velocidad_scripts( $html ) {
	$corte = stripos( $html, '</head>' );
	if ( ! preg_match_all( '~<script\b([^>]*)>(.*?)</script>\s*~is', $html, $todos, PREG_SET_ORDER | PREG_OFFSET_CAPTURE ) ) {
		return $html;
	}
	$mueve   = array();
	$destino = 0;
	foreach ( $todos as $s ) {
		$atr    = $s[1][0];
		$tiene  = (bool) preg_match( '~\bsrc=~i', $atr );
		$espera = (bool) preg_match( '~\b(?:defer|async)\b|type=["\'](?:module|text/plain|application/)~i', $atr );
		if ( $s[0][1] < $corte ) {
			if ( $tiene && ! $espera ) {
				$mueve[] = $s[0][0];
			} elseif ( ! $tiene && preg_match( '~jQuery|\$\(~', $s[2][0] ) ) {
				return $html; // Algo en la cabecera usa jQuery al momento: se queda donde está.
			}
			continue;
		}
		if ( ! $tiene && ! $espera && preg_match( '~jQuery|\$\(~', $s[2][0] ) || $tiene && ! $espera ) {
			$destino = $s[0][1];
			break;
		}
	}
	if ( ! $mueve || ! $destino ) {
		return $html;
	}
	$html = substr( $html, 0, $destino ) . implode( '', $mueve ) . substr( $html, $destino );
	foreach ( $mueve as $s ) {
		$p    = strpos( $html, $s );
		$html = substr( $html, 0, $p ) . substr( $html, $p + strlen( $s ) );
	}
	return $html;
}

/**
 * La imagen principal de una ficha o un artículo (la primera de su contenido, si es grande) se pide antes que nada,
 * y los logotipos dejan de tener preferencia. Devuelve la petición para la cabecera.
 */
function gabinete_velocidad_principal( &$html ) {
	$todas = array();
	$logo  = 0;
	preg_match_all( '~<img\b[^>]*>~i', $html, $m );
	foreach ( $m[0] as $img ) {
		if ( ! preg_match( '~alt="[^"]*logotipo~i', $img ) ) {
			$todas[] = $img;
			continue;
		}
		$otro = preg_replace( '~\s*fetchpriority="high"~', '', $img );
		if ( $logo++ && ! preg_match( '~\bloading=~', $otro ) ) { // El del pie de página, cuando se llegue a él.
			$otro = preg_replace( '~^<img~i', '<img loading="lazy"', $otro );
		}
		$html = str_replace( $img, $otro, $html );
	}
	$img = $todas[0] ?? '';
	if ( ! $img || ! is_singular( array( 'post', 'product' ) ) || preg_match( '~loading=["\']lazy~i', $img ) || ! preg_match( '~\bwidth="(\d+)"~', $img, $w ) || $w[1] < 400 || ! preg_match( '~\ssrc="([^"]+)"~', $img, $src ) ) {
		return '';
	}
	$pide = '<link rel="preload" as="image" fetchpriority="high" href="' . $src[1] . '"';
	if ( preg_match( '~\ssrcset="([^"]+)"~', $img, $set ) && preg_match( '~\ssizes="([^"]+)"~', $img, $med ) ) {
		$pide .= ' imagesrcset="' . $set[1] . '" imagesizes="' . $med[1] . '"';
	}
	return $pide . '>';
}

/** Portadas: las de más abajo esperan, y todas las que esperan se piden del tamaño en que se ven. */
function gabinete_velocidad_imagenes( $html ) {
	$desde = 0;
	$propio = strpos( $html, 'data-elementor-id="' . (int) get_queried_object_id() . '"' );
	if ( $propio && preg_match_all( '~<div\b[^>]*\be-parent\b[^>]*>~', $html, $m, PREG_OFFSET_CAPTURE, $propio ) && isset( $m[0][1] ) ) {
		$desde = $m[0][1][1]; // Donde empieza la segunda sección.
	}
	$salida = preg_replace_callback( '~<img\b[^>]*>~i', function ( $m ) use ( $desde ) {
		$img = $m[0][0];
		if ( $desde && $m[0][1] > $desde && ! preg_match( '~\b(?:loading|fetchpriority)=~i', $img ) ) {
			$img = preg_replace( '~^<img~i', '<img loading="lazy"', $img );
		}
		if ( preg_match( '~\bloading=["\']lazy~i', $img ) ) {
			$img = preg_replace( '~\bsizes="(\(max-width: \d+px\) 100vw, \d+px)"~', 'sizes="auto, $1"', $img );
		}
		return $img;
	}, $html, -1, $n, PREG_OFFSET_CAPTURE );
	return $salida ? $salida : $html;
}

function gabinete_velocidad_pagina( $html ) {
	$corte = stripos( $html, '</head>' );
	if ( false === $corte || http_response_code() >= 500 ) {
		return $html;
	}
	$cabeza = substr( $html, 0, $corte );
	$resto  = substr( $html, $corte );
	$css    = gabinete_velocidad_estilos( $cabeza );
	if ( $css ) {
		$antes = '';
		$fondo = gabinete_velocidad_fondo( $resto, $css );
		if ( $fondo ) {
			$pide  = '<link rel="preload" as="image" fetchpriority="high" href="%s"%s>';
			$antes = $fondo[2]
				? sprintf( $pide, esc_url( $fondo[2] ), ' media="(max-width:767px)"' ) . sprintf( $pide, esc_url( $fondo[1] ), ' media="(min-width:768px)"' )
				: sprintf( $pide, esc_url( $fondo[1] ), '' );
			if ( $fondo[2] ) {
				$css .= '@media(max-width:767px){' . $fondo[0] . '{background-image:url("' . esc_url_raw( $fondo[2] ) . '")}}';
			}
		}
		$url = gabinete_velocidad_guarda( $css );
		if ( $url ) {
			$principal = gabinete_velocidad_principal( $resto );
			$antes     = $antes ? $antes : $principal;
			// Lo que la página necesita va dentro de ella; la hoja entera llega después, sin hacer esperar, y ocupa su lugar.
			$criticos = gabinete_velocidad_criticos( $css, gabinete_velocidad_nombres( $html ) );
			$hoja     = '<link rel="stylesheet" id="gabinete-velocidad-css" href="' . esc_url( $url ) . '"';
			if ( strlen( $criticos ) > 2000 && false === stripos( $criticos, '</style' ) ) {
				$hoja = '<style id="gabinete-velocidad-ya">' . $criticos . '</style><script id="gabinete-velocidad-js">(function(d,w){var y=d.getElementById("gabinete-velocidad-ya"),q=["load","pointerdown","touchstart","keydown"];'
					. 'function c(){if(!y)return;var l=d.createElement("link"),v=y;y=0;q.forEach(function(e){w.removeEventListener(e,c)});l.rel="stylesheet";l.href=' . wp_json_encode( $url ) . ';l.onload=function(){v.remove()};v.after(l)}'
					. 'q.forEach(function(e){w.addEventListener(e,c,{passive:true})})})(document,window)</script><noscript>' . $hoja . '></noscript>';
			} else {
				$hoja .= '>';
			}
			$cabeza = str_replace( '<!--gabinete-velocidad-->', $hoja, $cabeza );
			$cabeza = preg_replace( '~<link\b[^>]*dns-prefetch[^>]*fonts\.googleapis[^>]*>\s*~i', '', $cabeza );
			if ( $antes ) {
				$cabeza = preg_replace( '~<title\b~i', $antes . '<title', $cabeza, 1 );
			}
			$html = $cabeza . $resto;
		}
	}
	return gabinete_velocidad_imagenes( gabinete_velocidad_scripts( $html ) );
}

add_action( 'template_redirect', function () {
	if ( is_admin() || is_user_logged_in() || is_feed() || is_robots() || is_customize_preview() || isset( $_GET['elementor-preview'] ) || 'GET' !== ( $_SERVER['REQUEST_METHOD'] ?? '' ) ) {
		return;
	}
	if ( GABINETE_VELOCIDAD_PRUEBA && ! isset( $_GET['velocidad'] ) ) {
		return;
	}
	if ( function_exists( 'is_cart' ) && ( is_cart() || is_checkout() || is_account_page() ) ) {
		return;
	}
	ob_start( 'gabinete_velocidad_pagina' ); // Antes que el de «Estilo de la web»: así recibe la página cuando aquel ha terminado.
}, 0 );

/* ---------- Letras: se copian una vez del repositorio ---------- */

add_action( 'admin_init', function () {
	list( $dir ) = gabinete_velocidad_carpeta();
	if ( ! current_user_can( 'manage_options' ) || get_option( 'gabinete_velocidad_letras' ) === GABINETE_VELOCIDAD_LETRAS || get_transient( 'gabinete_velocidad_copiando' ) ) {
		return;
	}
	set_transient( 'gabinete_velocidad_copiando', 1, 5 * MINUTE_IN_SECONDS );
	$raiz = 'https://raw.githubusercontent.com/ElGabineteNegro2026/gabinete-imagenes/' . GABINETE_VELOCIDAD_LETRAS . '/web/fuentes/';
	$baja = function ( $nombre ) use ( $raiz ) {
		$r = wp_remote_get( $raiz . $nombre, array( 'timeout' => 15 ) );
		return 200 === wp_remote_retrieve_response_code( $r ) ? wp_remote_retrieve_body( $r ) : '';
	};
	$hoja = $baja( 'letras.css' );
	if ( ! $hoja || ! preg_match_all( '~url\(([a-z-]+\.woff2)\)~', $hoja, $m ) || ! wp_mkdir_p( $dir . '/letras' ) ) {
		return;
	}
	foreach ( array_unique( $m[1] ) as $nombre ) {
		$letra = $baja( $nombre );
		if ( 'wOF2' !== substr( $letra, 0, 4 ) || ! file_put_contents( $dir . '/letras/' . $nombre, $letra ) ) {
			return;
		}
	}
	if ( file_put_contents( $dir . '/letras/letras.css', $hoja ) ) { // La hoja, al final: sin ella no se usa ninguna.
		update_option( 'gabinete_velocidad_letras', GABINETE_VELOCIDAD_LETRAS, false );
	}
} );

/** Una vez al día se borran las hojas que ninguna página ha pedido en dos meses. */
add_action( 'wp_scheduled_delete', function () {
	list( $dir ) = gabinete_velocidad_carpeta();
	foreach ( (array) glob( $dir . '/estilos-*' ) as $f ) {
		if ( is_file( $f ) && filemtime( $f ) < time() - 60 * DAY_IN_SECONDS ) {
			unlink( $f );
		}
	}
} );
