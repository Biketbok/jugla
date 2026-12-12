<?php
// Test temporaire : l'hébergement peut-il appeler Google en HTTPS ?
// Déposé puis supprimé par le workflow test-sortie-php.yml.
header('Content-Type: application/json');
$r = ['php' => PHP_VERSION, 'curl' => function_exists('curl_init'),
      'openssl' => extension_loaded('openssl'),
      'allow_url_fopen' => (bool) ini_get('allow_url_fopen')];
foreach (['token' => 'https://oauth2.googleapis.com/token',
          'gmail' => 'https://gmail.googleapis.com/gmail/v1/users/me/profile'] as $k => $u) {
  if (!$r['curl']) { $r[$k] = 'pas de curl'; continue; }
  $c = curl_init($u);
  curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 15,
    CURLOPT_POST => $k === 'token', CURLOPT_POSTFIELDS => $k === 'token' ? 'x=1' : null]);
  curl_exec($c);
  $r[$k] = ['http' => curl_getinfo($c, CURLINFO_HTTP_CODE), 'erreur' => curl_error($c)];
  curl_close($c);
}
echo json_encode($r);
