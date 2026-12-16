<?php
declare(strict_types=1);
// Only the dedicated LAN listener may serve this application.
$peer = $_SERVER['REMOTE_ADDR'] ?? '';
if ($peer !== '127.0.0.1') { http_response_code(403); exit; }
// Caddy overwrites this header; the backend listens only on loopback.
$ip = $_SERVER['HTTP_X_KUZ_CLIENT_IP'] ?? '';
if (!filter_var($ip,FILTER_VALIDATE_IP,FILTER_FLAG_IPV4) || !str_starts_with($ip,'10.47.14.')) {
    http_response_code(403); exit;
}
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
header('X-Frame-Options: DENY');
$path = parse_url($_SERVER['REQUEST_URI'] ?? '/',PHP_URL_PATH);
if (!in_array($path,['/','/index.php','/api.php','/assets/img/kuz_network_logo_transparent.png','/assets/fonts/Anta-Regular.ttf'],true)) {
    http_response_code(404); exit;
}
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'GET') {
    http_response_code(405); exit;
}
$hash = getenv('KUZ_WEB_PASSWORD_HASH');
$user = $_SERVER['PHP_AUTH_USER'] ?? '';
$password = $_SERVER['PHP_AUTH_PW'] ?? '';
if (!$hash || $user !== 'kuzadmin' || !password_verify($password,$hash)) {
    header('WWW-Authenticate: Basic realm="KUZCOIN read-only"');
    http_response_code(401); exit;
}
if ($path === '/assets/fonts/Anta-Regular.ttf') {
    header('Content-Type: font/ttf');
    readfile(__DIR__.'/public/assets/fonts/Anta-Regular.ttf');
    exit;
}
if ($path === '/assets/img/kuz_network_logo_transparent.png') {
    header('Content-Type: image/png');
    readfile(__DIR__.'/public/assets/img/kuz_network_logo_transparent.png');
    exit;
}
require __DIR__.'/public/'.($path === '/api.php' ? 'api.php' : 'index.php');
