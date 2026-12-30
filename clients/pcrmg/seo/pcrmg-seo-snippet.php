// PCRMG SEO: titles, descriptions, social tags, schema, clean sitemap.
// WPCode PHP snippet, "Run Everywhere". Turn the snippet off to undo all of it.

function pcrmg_seo_page() {
	$p = array(
		'' => array( 'Crypto Fraud Tracing & Investigation, Los Angeles | PCRMG', 'Lost crypto to a scam? PCRMG traces stolen Bitcoin and crypto on the blockchain and prepares forensic reports for police, exchanges and attorneys.' ),
		'about-crypto-recovery-company' => array( 'About PCRMG | Crypto Fraud Investigators in Los Angeles', 'Premier Consulting & Risk Management Group, LLC is a Los Angeles crypto fraud investigation firm, BBB accredited since 2019. Meet the team and how we work.' ),
		'cryptocurrency-scam-recovery-services' => array( 'Crypto Scam Investigation Services | PCRMG', 'Blockchain tracing, wallet analysis and forensic reports for crypto scam victims. See what we investigate and how our reports help police, exchanges and lawyers.' ),
		'crypto-fraud-recovery-process' => array( 'How a Crypto Fraud Investigation Works | PCRMG', 'Our process step by step: case review, blockchain tracing, and a clear forensic report you can give to police, exchanges and attorneys.' ),
		'crypto-scam-recovery-faqs' => array( 'Crypto Scam Recovery FAQs | PCRMG', 'Straight answers about crypto scam tracing: what we can and cannot do, what a tracing report is, what you need to start, costs and confidentiality.' ),
		'contact-crypto-scam-recovery' => array( 'Contact PCRMG | Start a Crypto Scam Case Review', 'Tell us what happened. An investigator reviews every case and replies by email or phone. Call +1 (934) 201-3499 or email support@pcrmg.llc.' ),
		'crypto-scam-recovery-blog' => array( 'Crypto Scam Guides for Victims | PCRMG Blog', 'Guides for crypto scam victims: how scams work, how to spot fake recovery services, and what to do after losing Bitcoin or other crypto.' ),
		'trust-pilot-review' => array( 'PCRMG Reviews on Trustpilot', 'Read what clients say about Premier Consulting & Risk Management Group, LLC on Trustpilot.' ),
		'privacy-policy' => array( 'Privacy Policy | PCRMG', 'How Premier Consulting & Risk Management Group, LLC collects, uses and protects your personal information.' ),
		'terms-and-conditions' => array( 'Terms and Conditions | PCRMG', 'The terms for using the PCRMG website and our crypto fraud investigation services.' ),
	);
	if ( is_front_page() ) { return $p['']; }
	if ( is_page() ) { $o = get_queried_object(); if ( $o && isset( $p[ $o->post_name ] ) ) { return $p[ $o->post_name ]; } }
	return null;
}

// pages that should not appear in Google
function pcrmg_seo_hidden() { return array( 'thank-you', 'sample', 'hello-world' ); }
function pcrmg_seo_is_hidden() {
	if ( ! is_singular() ) { return false; }
	$o = get_queried_object();
	return $o && in_array( $o->post_name, pcrmg_seo_hidden(), true );
}

// titles
add_filter( 'pre_get_document_title', function ( $t ) { $d = pcrmg_seo_page(); return $d ? $d[0] : $t; }, 99 );
add_filter( 'document_title_parts', function ( $parts ) { $parts['site'] = 'PCRMG'; return $parts; }, 99 );

// description + social tags
add_action( 'wp_head', function () {
	$d = pcrmg_seo_page();
	$title = $d ? $d[0] : wp_get_document_title();
	$desc  = $d ? $d[1] : 'Premier Consulting & Risk Management Group, LLC: crypto fraud tracing and investigation in Los Angeles.';
	$url   = is_front_page() ? home_url( '/' ) : ( is_singular() ? get_permalink() : home_url( add_query_arg( array() ) ) );
	$img   = 'https://pcrmg.llc/wp-content/uploads/2026/12/a_clean_transparent_background_png_logo_graphic_de.png';
	echo "\n<!-- PCRMG SEO -->\n";
	echo '<meta name="description" content="' . esc_attr( $desc ) . '">' . "\n";
	echo '<meta property="og:type" content="website">' . "\n";
	echo '<meta property="og:site_name" content="Premier Consulting &amp; Risk Management Group">' . "\n";
	echo '<meta property="og:title" content="' . esc_attr( $title ) . '">' . "\n";
	echo '<meta property="og:description" content="' . esc_attr( $desc ) . '">' . "\n";
	echo '<meta property="og:url" content="' . esc_url( $url ) . '">' . "\n";
	echo '<meta property="og:image" content="' . esc_url( $img ) . '">' . "\n";
	echo '<meta property="og:locale" content="en_US">' . "\n";
	echo '<meta name="twitter:card" content="summary">' . "\n";
	if ( is_front_page() ) {
		$org = array(
			'@context' => 'https://schema.org',
			'@type'    => 'ProfessionalService',
			'@id'      => home_url( '/#business' ),
			'name'     => 'Premier Consulting & Risk Management Group, LLC',
			'alternateName' => 'PCRMG',
			'url'      => home_url( '/' ),
			'logo'     => $img,
			'image'    => $img,
			'description' => 'Crypto fraud tracing and investigation for scam victims. Forensic blockchain reports for police, exchanges and attorneys.',
			'telephone' => '+1-934-201-3499',
			'email'    => 'support@pcrmg.llc',
			'address'  => array( '@type' => 'PostalAddress', 'addressLocality' => 'Los Angeles', 'addressRegion' => 'CA', 'postalCode' => '90045-6726', 'addressCountry' => 'US' ),
			'areaServed' => 'US',
			'sameAs'   => array( 'https://www.bbb.org/us/ca/los-angeles/profile/investigator/premier-consulting-risk-management-group-llc-1216-1083734' ),
		);
		$site = array( '@context' => 'https://schema.org', '@type' => 'WebSite', 'name' => 'PCRMG', 'url' => home_url( '/' ), 'publisher' => array( '@id' => home_url( '/#business' ) ) );
		echo '<script type="application/ld+json">' . wp_json_encode( $org, JSON_UNESCAPED_SLASHES ) . '</script>' . "\n";
		echo '<script type="application/ld+json">' . wp_json_encode( $site, JSON_UNESCAPED_SLASHES ) . '</script>' . "\n";
	}
}, 1 );

// noindex for pages that should not be in Google
add_filter( 'wp_robots', function ( $r ) {
	if ( pcrmg_seo_is_hidden() || is_search() || is_author() || is_date() ) { $r['noindex'] = true; $r['follow'] = true; unset( $r['max-image-preview'] ); }
	else { $r['max-image-preview'] = 'large'; }
	return $r;
} );

// clean sitemap: no templates, no users, no hidden pages, no empty categories
add_filter( 'wp_sitemaps_post_types', function ( $t ) { unset( $t['elementor-hf'], $t['elementor_library'], $t['e-landing-page'] ); return $t; } );
add_filter( 'wp_sitemaps_add_provider', function ( $p, $name ) { return 'users' === $name ? false : $p; }, 10, 2 );
add_filter( 'wp_sitemaps_taxonomies', function ( $t ) { unset( $t['category'], $t['post_tag'], $t['post_format'] ); return $t; } );
add_filter( 'wp_sitemaps_posts_query_args', function ( $args ) {
	$ids = array();
	foreach ( pcrmg_seo_hidden() as $slug ) {
		foreach ( array( 'page', 'post' ) as $type ) { $o = get_page_by_path( $slug, OBJECT, $type ); if ( $o ) { $ids[] = $o->ID; } }
	}
	$args['post__not_in'] = array_merge( isset( $args['post__not_in'] ) ? (array) $args['post__not_in'] : array(), $ids );
	return $args;
} );

// robots.txt points to "/?sitemap.xml": send that address to the real sitemap
add_action( 'parse_request', function () {
	if ( isset( $_GET['sitemap_xml'] ) || isset( $_GET['sitemap.xml'] ) ) { wp_safe_redirect( home_url( '/wp-sitemap.xml' ), 301 ); exit; }
}, 1 );
