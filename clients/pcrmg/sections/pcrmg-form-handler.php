<?php
/**
 * PCRMG "Submit a case" form handler.
 * Paste into the Code Snippets plugin (Run everywhere) or the child theme's functions.php.
 * Emails each case to support@pcrmg.llc. The page then redirects to /thank-you/.
 */
add_action( 'wp_ajax_pcrmg_case', 'pcrmg_case_submit' );
add_action( 'wp_ajax_nopriv_pcrmg_case', 'pcrmg_case_submit' );

function pcrmg_case_submit() {
	// Spam trap: real visitors never fill the hidden "website" field.
	if ( ! empty( $_POST['website'] ) ) {
		wp_send_json_success();
	}

	// Limit to 5 cases per hour per IP.
	$ip   = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
	$key  = 'pcrmg_case_' . md5( $ip );
	$hits = (int) get_transient( $key );
	if ( $hits >= 5 ) {
		wp_send_json_error( 'Too many submissions. Please call (323) 528-5393.', 429 );
	}

	$name    = sanitize_text_field( wp_unslash( $_POST['name'] ?? '' ) );
	$email   = sanitize_email( wp_unslash( $_POST['email'] ?? '' ) );
	$phone   = sanitize_text_field( wp_unslash( $_POST['phone'] ?? '' ) );
	$amount  = sanitize_text_field( wp_unslash( $_POST['amount'] ?? '' ) );
	$message = sanitize_textarea_field( wp_unslash( $_POST['message'] ?? '' ) );

	if ( '' === $name || ! is_email( $email ) || strlen( preg_replace( '/\D/', '', $phone ) ) < 7 || strlen( $message ) < 10 ) {
		wp_send_json_error( 'Please fill in every required field.', 400 );
	}

	$body  = "New case submitted on pcrmg.llc\n\n";
	$body .= "Name: {$name}\nEmail: {$email}\nPhone: {$phone}\n";
	$body .= 'Amount lost: ' . ( $amount ? '$' . $amount : 'not given' ) . "\n\n";
	$body .= "Message:\n{$message}\n\n";
	$body .= 'Submitted: ' . wp_date( 'F j, Y g:i a T' ) . "\nIP: {$ip}\n";

	$sent = wp_mail(
		'support@pcrmg.llc',
		'New case: ' . $name,
		$body,
		array( 'Reply-To: ' . $name . ' <' . $email . '>' )
	);

	if ( ! $sent ) {
		wp_send_json_error( 'Mail failed.', 500 );
	}
	set_transient( $key, $hits + 1, HOUR_IN_SECONDS );
	wp_send_json_success();
}
