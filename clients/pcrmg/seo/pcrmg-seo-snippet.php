// PCRMG SEO extras (All in One SEO handles titles, descriptions, social tags,
// Organization/WebSite/BreadcrumbList schema, robots and the sitemap).
// This snippet only adds what AIOSEO Lite cannot: Service schema, and a
// redirect for the old sitemap address that Google may still have.

// Service schema on the home and services pages, linked to AIOSEO's Organization node.
add_action( 'wp_head', function () {
	if ( ! is_front_page() && ! is_page( 'cryptocurrency-scam-recovery-services' ) ) { return; }
	$org  = array( '@id' => home_url( '/#organization' ) );
	$area = array( '@type' => 'Country', 'name' => 'United States' );
	$list = array(
		array( 'Cryptocurrency tracing', 'Follows stolen Bitcoin, Ethereum, USDT and other crypto across wallets, bridges and exchanges on the blockchain.' ),
		array( 'Blockchain forensic report', 'A written report with a fund-flow map, transaction table, wallet clusters and findings, for police, exchanges and attorneys.' ),
		array( 'Crypto wallet investigation', 'Analysis of the wallets involved in a scam, including clustering and links to known services.' ),
		array( 'Exchange identification', 'Identifies the exchanges where traced funds arrived, so a freeze or information request can be sent with evidence.' ),
		array( 'Crypto and investment scam assessment', 'Review of a suspected crypto, forex or investment platform scam to judge what can realistically be traced.' ),
		array( 'Law enforcement support', 'Helps victims prepare evidence and reports for the FBI IC3, local police and other agencies.' ),
	);
	$items = array();
	foreach ( $list as $s ) {
		$items[] = array( '@type' => 'Offer', 'itemOffered' => array( '@type' => 'Service', 'name' => $s[0], 'description' => $s[1], 'provider' => $org, 'areaServed' => $area ) );
	}
	$service = array(
		'@context'    => 'https://schema.org',
		'@type'       => 'Service',
		'@id'         => home_url( '/cryptocurrency-scam-recovery-services/#service' ),
		'name'        => 'Crypto fraud investigation and recovery support',
		'serviceType' => 'Cryptocurrency fraud investigation and blockchain tracing',
		'description' => 'Blockchain tracing and forensic reporting for victims of crypto and investment scams. Reports support recovery efforts by police, exchanges and attorneys. Recovery is not guaranteed.',
		'url'         => home_url( '/cryptocurrency-scam-recovery-services/' ),
		'provider'    => $org,
		'areaServed'  => $area,
		'hasOfferCatalog' => array( '@type' => 'OfferCatalog', 'name' => 'Crypto fraud investigation services', 'itemListElement' => $items ),
	);
	echo '<script type="application/ld+json">' . wp_json_encode( $service, JSON_UNESCAPED_SLASHES ) . '</script>' . "\n";
}, 20 );

// The hacked robots.txt sent Google to "/?sitemap.xml": forward it to the real sitemap.
add_action( 'parse_request', function () {
	if ( isset( $_GET['sitemap_xml'] ) || isset( $_GET['sitemap.xml'] ) ) { wp_safe_redirect( home_url( '/sitemap.xml' ), 301 ); exit; }
}, 1 );
