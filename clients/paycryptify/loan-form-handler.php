<?php
/**
 * PayCryptify loan application -> Postmark email.
 * WPCode: Add Snippet > PHP Snippet > Auto Insert > Run Everywhere > Active.
 * Paste your Postmark Server API token below, between the quotes.
 */
define( 'PCY_POSTMARK_TOKEN', 'PASTE_POSTMARK_TOKEN_HERE' );
define( 'PCY_MAIL_TO', 'Admin@paycryptify.com' );
define( 'PCY_MAIL_FROM', 'Admin@paycryptify.com' ); // must be a verified Sender Signature or domain in Postmark
define( 'PCY_MAX_FILE', 3 * 1024 * 1024 );         // 3 MB per file (Postmark limit is 10 MB per email)

add_action( 'wp_ajax_pcy_loan', 'pcy_loan_handle' );
add_action( 'wp_ajax_nopriv_pcy_loan', 'pcy_loan_handle' );

function pcy_loan_handle() {
	// Spam trap: real people never fill this hidden field.
	if ( ! empty( $_POST['_honey'] ) ) {
		wp_send_json_success();
	}

	// Max 5 applications per hour from one IP.
	$ip  = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : 'x';
	$key = 'pcy_rl_' . md5( $ip );
	$n   = (int) get_transient( $key );
	if ( $n >= 5 && ! current_user_can( 'manage_options' ) ) {
		wp_send_json_error( array( 'msg' => 'Too many attempts. Try again in an hour.' ), 429 );
	}
	set_transient( $key, $n + 1, HOUR_IN_SECONDS );

	$skip  = array( 'action', '_honey' );
	$rows  = array();
	$email = '';
	$count = 0;
	foreach ( $_POST as $k => $v ) {
		if ( in_array( $k, $skip, true ) || is_array( $v ) || ++$count > 60 ) {
			continue;
		}
		$label = sanitize_text_field( str_replace( '_', ' ', $k ) );
		$value = sanitize_textarea_field( wp_unslash( mb_substr( $v, 0, 2000 ) ) );
		if ( 'Email' === $label && is_email( $value ) ) {
			$email = $value;
		}
		$rows[] = array( $label, $value );
	}
	if ( ! $email || count( $rows ) < 5 ) {
		wp_send_json_error( array( 'msg' => 'Missing details.' ), 400 );
	}

	$attachments = array();
	$allowed     = array( 'jpg' => 'image/jpeg', 'jpeg' => 'image/jpeg', 'png' => 'image/png', 'pdf' => 'application/pdf' );
	foreach ( $_FILES as $k => $f ) {
		if ( is_array( $f['name'] ) || UPLOAD_ERR_OK !== $f['error'] || ! is_uploaded_file( $f['tmp_name'] ) ) {
			continue;
		}
		if ( $f['size'] > PCY_MAX_FILE ) {
			wp_send_json_error( array( 'msg' => 'A file is larger than 3 MB.' ), 400 );
		}
		$check = wp_check_filetype_and_ext( $f['tmp_name'], $f['name'], $allowed );
		if ( empty( $check['type'] ) ) {
			wp_send_json_error( array( 'msg' => 'Upload JPG, PNG or PDF files only.' ), 400 );
		}
		$label         = sanitize_text_field( str_replace( '_', ' ', $k ) );
		$attachments[] = array(
			'Name'        => sanitize_file_name( $label . '.' . $check['ext'] ),
			'Content'     => base64_encode( file_get_contents( $f['tmp_name'] ) ),
			'ContentType' => $check['type'],
		);
		$rows[] = array( $label, 'Attached: ' . sanitize_file_name( $f['name'] ) );
	}

	$name = trim( pcy_row( $rows, 'First name' ) . ' ' . pcy_row( $rows, 'Last name' ) );
	$html = '<h2 style="font-family:Arial,sans-serif">New loan application</h2><table cellpadding="8" style="border-collapse:collapse;font-family:Arial,sans-serif;font-size:14px">';
	$text = "New loan application\n\n";
	foreach ( $rows as $r ) {
		$html .= '<tr><td style="border-bottom:1px solid #ddd;color:#555"><b>' . esc_html( $r[0] ) . '</b></td><td style="border-bottom:1px solid #ddd">' . esc_html( $r[1] ) . '</td></tr>';
		$text .= $r[0] . ': ' . $r[1] . "\n";
	}
	$html .= '</table>';

	$res = wp_remote_post(
		'https://api.postmarkapp.com/email',
		array(
			'timeout' => 30,
			'headers' => array(
				'Accept'                  => 'application/json',
				'Content-Type'            => 'application/json',
				'X-Postmark-Server-Token' => PCY_POSTMARK_TOKEN,
			),
			'body'    => wp_json_encode(
				array(
					'From'          => PCY_MAIL_FROM,
					'To'            => PCY_MAIL_TO,
					'ReplyTo'       => $email,
					'Subject'       => 'New loan application: ' . ( $name ? $name : $email ) . ' - ' . pcy_row( $rows, 'Loan amount' ),
					'HtmlBody'      => $html,
					'TextBody'      => $text,
					'MessageStream' => 'outbound',
					'Attachments'   => $attachments,
				)
			),
		)
	);

	if ( is_wp_error( $res ) || 200 !== wp_remote_retrieve_response_code( $res ) ) {
		$why = is_wp_error( $res ) ? $res->get_error_message() : wp_remote_retrieve_body( $res );
		$j   = json_decode( $why, true );
		if ( is_array( $j ) && isset( $j['Message'] ) ) {
			$why = 'Postmark error ' . $j['ErrorCode'] . ': ' . $j['Message'];
		}
		error_log( 'PCY Postmark error: ' . $why );
		// Logged-in admins see the real reason; visitors see a short message.
		$msg = current_user_can( 'manage_options' ) ? 'Could not send. ' . sanitize_text_field( $why ) : 'Could not send.';
		wp_send_json_error( array( 'msg' => $msg ), 500 );
	}
	wp_send_json_success();
}

function pcy_row( $rows, $label ) {
	foreach ( $rows as $r ) {
		if ( $r[0] === $label ) {
			return $r[1];
		}
	}
	return '';
}
