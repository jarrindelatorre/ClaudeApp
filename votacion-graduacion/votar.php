<?php
// Recibe los votos de index.html y los guarda en datos/votos.json
require __DIR__ . '/config.php';
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function responder(array $o) { echo json_encode($o, JSON_UNESCAPED_UNICODE); exit; }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') responder(['ok' => false, 'error' => 'metodo']);
$in = json_decode(file_get_contents('php://input'), true) ?: [];
$estudiante = trim(mb_substr((string)($in['estudiante'] ?? ''), 0, 80));
$correo = mb_strtolower(trim(mb_substr((string)($in['correo'] ?? ''), 0, 120)));
$accion = (string)($in['accion'] ?? '');
$clave = clave_familia($estudiante);

if (mb_strlen($clave) < 3 || !filter_var($correo, FILTER_VALIDATE_EMAIL)) responder(['ok' => false, 'error' => 'datos']);

if (!is_dir(dirname(ARCHIVO_VOTOS))) @mkdir(dirname(ARCHIVO_VOTOS), 0755, true);
$fp = fopen(ARCHIVO_VOTOS, 'c+');
if (!$fp) responder(['ok' => false, 'error' => 'servidor']);
flock($fp, LOCK_EX);
$votos = json_decode(stream_get_contents($fp), true) ?: [];
$actual = $votos[$clave] ?? null;

if ($actual && $actual['correo'] !== $correo) {
  flock($fp, LOCK_UN); fclose($fp);
  responder(['ok' => false, 'error' => 'otro_correo']);
}

if ($accion === 'consultar') {
  flock($fp, LOCK_UN); fclose($fp);
  responder(['ok' => true, 'opcion' => $actual['opcion'] ?? null, 'abierta' => VOTACION_ABIERTA,
             'resultados' => $actual ? conteo($votos) : null]);
}

if ($accion === 'votar') {
  if (!VOTACION_ABIERTA) { flock($fp, LOCK_UN); fclose($fp); responder(['ok' => false, 'error' => 'cerrada']); }
  $op = (string)($in['opcion'] ?? '');
  if (!isset(OPCIONES[$op])) { flock($fp, LOCK_UN); fclose($fp); responder(['ok' => false, 'error' => 'opcion']); }
  $ahora = date('Y-m-d H:i:s');
  $cambios = $actual ? ($actual['cambios'] + ($actual['opcion'] !== $op ? 1 : 0)) : 0;
  $votos[$clave] = ['estudiante' => $estudiante, 'correo' => $correo, 'opcion' => $op, 'fecha' => $ahora, 'cambios' => $cambios];
  ftruncate($fp, 0); rewind($fp);
  fwrite($fp, json_encode($votos, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT));
  fflush($fp); flock($fp, LOCK_UN); fclose($fp);
  $h = fopen(ARCHIVO_HISTORIAL, 'a');
  if ($h) { fputcsv($h, [$ahora, $estudiante, $correo, $actual ? 'cambio' : 'voto', OPCIONES[$op]]); fclose($h); }
  responder(['ok' => true, 'opcion' => $op, 'abierta' => true, 'resultados' => conteo($votos)]);
}

flock($fp, LOCK_UN); fclose($fp);
responder(['ok' => false, 'error' => 'accion']);
