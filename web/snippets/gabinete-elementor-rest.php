<?php
/**
 * El Gabinete Negro · acceso del agente web a los diseños de Elementor (REST)
 *
 * Añade dos rutas, solo para usuarios que pueden editar la página:
 *   GET  /wp-json/gabinete/v1/elementor/<id>   → devuelve el diseño de Elementor de la página
 *   POST /wp-json/gabinete/v1/elementor/<id>   → lo sustituye ({"data": "<JSON de Elementor>"})
 * Antes de cada cambio guarda una copia del diseño anterior (meta _gabinete_elementor_copia)
 * y después borra la caché de CSS de Elementor para que la página se vea al momento.
 * Para quitar el acceso: desactivar este fragmento en Code Snippets.
 */
add_action( 'rest_api_init', function () {
	register_rest_route( 'gabinete/v1', '/elementor/(?P<id>\d+)', array(
		array(
			'methods'             => 'GET',
			'permission_callback' => function ( $req ) {
				return current_user_can( 'edit_post', (int) $req['id'] );
			},
			'callback'            => function ( $req ) {
				$id = (int) $req['id'];
				if ( ! get_post( $id ) ) {
					return new WP_Error( 'no_existe', 'No existe esa página.', array( 'status' => 404 ) );
				}
				return array(
					'id'         => $id,
					'titulo'     => get_the_title( $id ),
					'modificado' => get_post_modified_time( 'c', true, $id ),
					'data'       => get_post_meta( $id, '_elementor_data', true ),
				);
			},
		),
		array(
			'methods'             => 'POST',
			'permission_callback' => function ( $req ) {
				return current_user_can( 'edit_post', (int) $req['id'] );
			},
			'callback'            => function ( $req ) {
				$id   = (int) $req['id'];
				$data = $req->get_param( 'data' );
				if ( ! get_post( $id ) ) {
					return new WP_Error( 'no_existe', 'No existe esa página.', array( 'status' => 404 ) );
				}
				if ( ! is_string( $data ) || ! is_array( json_decode( $data, true ) ) ) {
					return new WP_Error( 'json_invalido', 'El diseño no es un JSON válido de Elementor.', array( 'status' => 400 ) );
				}
				// Copia de seguridad del diseño anterior.
				update_post_meta( $id, '_gabinete_elementor_copia', wp_slash( get_post_meta( $id, '_elementor_data', true ) ) );
				// Guardar el nuevo diseño (Elementor lo guarda «slasheado»).
				update_post_meta( $id, '_elementor_data', wp_slash( $data ) );
				update_post_meta( $id, '_elementor_edit_mode', 'builder' );
				// Que la página cambie también su fecha de modificación.
				wp_update_post( array( 'ID' => $id ) );
				// Vaciar la caché de CSS de Elementor.
				delete_post_meta( $id, '_elementor_css' );
				if ( class_exists( '\Elementor\Plugin' ) ) {
					\Elementor\Plugin::$instance->files_manager->clear_cache();
				}
				return array( 'id' => $id, 'guardado' => true, 'modificado' => get_post_modified_time( 'c', true, $id ) );
			},
		),
	) );
} );
