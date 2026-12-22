<?php
// Formulaire de contact de jugla-combustibles.fr -> Gmail (API, portée gmail.send).
// Expéditeur et destinataire : contact@jugla-combustibles.fr (alias « Envoyer en tant que »
// de contact@sarajugla.com). Reply-To : le visiteur.
// Les secrets vivent hors du dossier public : ../formulaire/config.php, écrit par le
// déploiement (GitHub Action) à partir des secrets GitHub. Rien de secret dans ce fichier.
// Chaque échec technique est consigné dans ../formulaire/erreurs.log (sans donnée
// personnelle) ; le workflow « Surveillance formulaire » le lit chaque jour et alerte.

declare(strict_types=1);

const ADRESSE = 'contact@jugla-combustibles.fr';
const TELEPHONE = '06 37 44 78 03';
const LIMITE_PAR_HEURE = 5;

$dossier = dirname(__DIR__) . '/formulaire';

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

function repondre(int $code, bool $ok, string $message): never
{
    http_response_code($code);
    echo json_encode(['ok' => $ok, 'message' => $message], JSON_UNESCAPED_UNICODE);
    exit;
}

function journaliser(string $dossier, string $code, string $detail = ''): void
{
    if (!is_dir($dossier)) {
        @mkdir($dossier, 0700, true);
    }
    $detail = preg_replace('/[\r\n]+/', ' ', mb_substr($detail, 0, 300));
    @file_put_contents($dossier . '/erreurs.log', gmdate('c') . " | $code | $detail\n", FILE_APPEND | LOCK_EX);
}

function echec_technique(string $dossier, string $code, string $detail = ''): never
{
    journaliser($dossier, $code, $detail);
    repondre(500, false, "L'envoi a échoué de notre côté. Appelez-nous au " . TELEPHONE . ', ou réessayez dans quelques minutes.');
}

function champ(string $nom, int $max): string
{
    $v = isset($_POST[$nom]) && is_string($_POST[$nom]) ? trim($_POST[$nom]) : '';
    return mb_substr($v, 0, $max);
}

function entete_utf8(string $texte): string
{
    return '=?UTF-8?B?' . base64_encode($texte) . '?=';
}

function base64url(string $s): string
{
    return rtrim(strtr(base64_encode($s), '+/', '-_'), '=');
}

function appel(string $url, array $options): array
{
    $ch = curl_init($url);
    curl_setopt_array($ch, $options + [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT => 15,
    ]);
    $corps = curl_exec($ch);
    $code = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
    $err = curl_error($ch);
    curl_close($ch);
    return [$code, $corps === false ? '' : (string) $corps, $err];
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    repondre(405, false, 'Méthode non autorisée.');
}

// --- Anti-spam : champ piège, délai minimal, limitation par IP. Un robot reçoit un faux succès.
$t = (int) champ('t', 20);
$ecoule = (int) floor(microtime(true) * 1000) - $t;
if (champ('site_web', 200) !== '' || $t <= 0 || $ecoule < 3000 || $ecoule > 86400000) {
    repondre(200, true, 'Merci, votre demande a bien été envoyée.');
}

if (!is_dir($dossier . '/limites')) {
    @mkdir($dossier . '/limites', 0700, true);
}
$ip = (string) ($_SERVER['REMOTE_ADDR'] ?? '');
// Les empreintes de plus de 24 h sont effacées (durée annoncée dans la politique de confidentialité).
foreach (glob($dossier . '/limites/*.json') ?: [] as $f) {
    if (@filemtime($f) < time() - 86400) {
        @unlink($f);
    }
}
$fichier_ip = $dossier . '/limites/' . hash('sha256', 'jugla|' . $ip) . '.json';
$maintenant = time();
$horodatages = [];
if (is_file($fichier_ip)) {
    $horodatages = array_filter(
        (array) json_decode((string) @file_get_contents($fichier_ip), true),
        fn($h) => is_int($h) && $h > $maintenant - 3600
    );
}
if (count($horodatages) >= LIMITE_PAR_HEURE) {
    repondre(429, false, 'Trop de demandes envoyées depuis votre connexion. Réessayez dans une heure, ou appelez-nous au ' . TELEPHONE . '.');
}

// --- Validation (mêmes champs que le formulaire Divi d'origine).
$nom = preg_replace('/[\r\n\t]+/', ' ', champ('nom', 120));
$mail = champ('email', 200);
$combustible = champ('combustible', 20);
$tel = preg_replace('/[\r\n\t]+/', ' ', champ('telephone', 40));
$message = champ('message', 5000);

$manquants = [];
if ($nom === '') $manquants[] = 'Votre nom et prénom';
if ($mail === '') $manquants[] = 'Email';
if (!in_array($combustible, ['Bois', 'Fioul', 'Gazole'], true)) $manquants[] = 'Quel combustible vous intéresse ?';
if ($tel === '') $manquants[] = 'Un numéro de téléphone';
if ($message === '') $manquants[] = 'Votre demande';
if ($manquants) {
    repondre(422, false, 'Veuillez remplir les champs suivants : ' . implode(', ', $manquants) . '.');
}
if (!filter_var($mail, FILTER_VALIDATE_EMAIL)) {
    repondre(422, false, 'Adresse e-mail invalide.');
}
if (!preg_match('/^[0-9 .+\-()]{6,40}$/', $tel)) {
    repondre(422, false, 'Numéro de téléphone invalide (chiffres uniquement).');
}

// --- Configuration (secrets) hors du dossier public.
$config = @include $dossier . '/config.php';
if (!is_array($config) || empty($config['client_id']) || empty($config['client_secret']) || empty($config['refresh_token'])) {
    echec_technique($dossier, 'config', 'formulaire/config.php absent ou incomplet');
}

// --- Jeton d'accès (mis en cache ~55 min hors du dossier public).
$cache = $dossier . '/jeton.json';
$jeton = null;
$c = is_file($cache) ? json_decode((string) @file_get_contents($cache), true) : null;
if (is_array($c) && ($c['expire'] ?? 0) > $maintenant + 60 && !empty($c['jeton'])) {
    $jeton = $c['jeton'];
}
if ($jeton === null) {
    [$code, $corps, $err] = appel($config['url_jeton'] ?? 'https://oauth2.googleapis.com/token', [
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => http_build_query([
            'client_id' => $config['client_id'],
            'client_secret' => $config['client_secret'],
            'refresh_token' => $config['refresh_token'],
            'grant_type' => 'refresh_token',
        ]),
    ]);
    $r = json_decode($corps, true);
    if ($code !== 200 || empty($r['access_token'])) {
        $quoi = is_array($r) ? ($r['error'] ?? '') . ' ' . ($r['error_description'] ?? '') : $err;
        echec_technique($dossier, 'jeton', "HTTP $code $quoi");
    }
    $jeton = $r['access_token'];
    @file_put_contents($cache, json_encode(['jeton' => $jeton, 'expire' => $maintenant + (int) ($r['expires_in'] ?? 3600) - 300]), LOCK_EX);
    @chmod($cache, 0600);
}

// --- Le mail.
$objet = "Demande site — $combustible — $nom";
$texte = "Nouvelle demande depuis le formulaire de contact de jugla-combustibles.fr\n\n"
    . "Nom et prénom : $nom\n"
    . "E-mail : $mail\n"
    . "Téléphone : $tel\n"
    . "Combustible : $combustible\n\n"
    . "Message :\n$message\n\n"
    . "—\nEnvoyé le " . (new DateTime('now', new DateTimeZone('Europe/Paris')))->format('d/m/Y à H:i')
    . ". Répondre à ce mail répond directement au client.\n";

$brut = 'From: ' . entete_utf8('Site Jugla Combustibles') . ' <' . ADRESSE . ">\r\n"
    . 'To: ' . ADRESSE . "\r\n"
    . 'Reply-To: ' . entete_utf8($nom) . " <$mail>\r\n"
    . 'Subject: ' . entete_utf8($objet) . "\r\n"
    . "MIME-Version: 1.0\r\n"
    . "Content-Type: text/plain; charset=UTF-8\r\n"
    . "Content-Transfer-Encoding: base64\r\n\r\n"
    . chunk_split(base64_encode($texte));

[$code, $corps, $err] = appel($config['url_envoi'] ?? 'https://gmail.googleapis.com/gmail/v1/users/me/messages/send', [
    CURLOPT_POST => true,
    CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . $jeton, 'Content-Type: application/json'],
    CURLOPT_POSTFIELDS => json_encode(['raw' => base64url($brut)]),
]);
if ($code !== 200) {
    if ($code === 401) {
        @unlink($cache);
    }
    $r = json_decode($corps, true);
    $quoi = is_array($r) ? (string) ($r['error']['status'] ?? '') . ' ' . (string) ($r['error']['message'] ?? '') : $err;
    echec_technique($dossier, 'envoi', "HTTP $code $quoi");
}

$horodatages[] = $maintenant;
@file_put_contents($fichier_ip, json_encode(array_values($horodatages)), LOCK_EX);

repondre(200, true, 'Merci, votre demande a bien été envoyée. Nous vous répondons rapidement.');
