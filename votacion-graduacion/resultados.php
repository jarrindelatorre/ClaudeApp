<?php
// Página para el organizador: resultados, lista de votos y descarga para Excel / Google Sheets.
require __DIR__ . '/config.php';
session_start();
if (isset($_POST['clave']) && hash_equals(CLAVE_ADMIN, (string)$_POST['clave'])) $_SESSION['admin'] = true;
if (isset($_GET['salir'])) { session_destroy(); header('Location: resultados.php'); exit; }
$ok = !empty($_SESSION['admin']) && CLAVE_ADMIN !== 'cambia-esta-clave';
$votos = is_file(ARCHIVO_VOTOS) ? (json_decode(file_get_contents(ARCHIVO_VOTOS), true) ?: []) : [];

if ($ok && isset($_GET['csv'])) {
  header('Content-Type: text/csv; charset=utf-8');
  header('Content-Disposition: attachment; filename="votos-graduacion.csv"');
  $o = fopen('php://output', 'w'); fwrite($o, "\xEF\xBB\xBF");
  fputcsv($o, ['Estudiante', 'Correo', 'Opción', 'Fecha', 'Cambios de voto']);
  foreach ($votos as $v) fputcsv($o, [$v['estudiante'], $v['correo'], OPCIONES[$v['opcion']] ?? $v['opcion'], $v['fecha'], $v['cambios']]);
  exit;
}
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
?><!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Resultados de la votación</title>
<style>
body{font:16px/1.5 system-ui,sans-serif;margin:0;padding:24px max(5vw,16px);color:#16171b;background:#fff}
h1{margin:0 0 16px;font-size:30px}.box{max-width:900px}
.row{display:grid;grid-template-columns:minmax(0,16em) minmax(0,1fr) 6em;gap:12px;align-items:center;margin:8px 0}
.bar{height:22px;background:#f0f0f3;border-radius:6px;overflow:hidden}.bar i{display:block;height:100%;background:#9a6b12}
.row b{text-align:right}table{border-collapse:collapse;width:100%;font-size:14px}th,td{padding:8px;border-bottom:1px solid #e3e4e8;text-align:left}
.scroll{overflow-x:auto;margin-top:20px}a.btn,button{display:inline-block;padding:10px 16px;border-radius:10px;background:#9a6b12;color:#fff;border:0;font:600 15px system-ui;text-decoration:none;cursor:pointer}
input{font:16px system-ui;padding:10px;border:1px solid #ccc;border-radius:8px}.muted{color:#5d606a;font-size:14px}
</style></head><body><div class="box">
<h1>Resultados de la votación</h1>
<?php if (CLAVE_ADMIN === 'cambia-esta-clave'): ?>
  <p>Antes de usar esta página, cambia la clave en <b>config.php</b>.</p>
<?php elseif (!$ok): ?>
  <form method="post"><p>Clave del organizador:</p><input type="password" name="clave" autofocus> <button>Entrar</button></form>
<?php else: $r = conteo($votos); $n = max(1, $r['total']); ?>
  <p class="muted"><?= $r["total"] ?> <?= $r["total"] == 1 ? "familia ha" : "familias han" ?> votado · Votación <?= VOTACION_ABIERTA ? 'abierta' : 'cerrada' ?></p>
  <?php foreach (OPCIONES as $k => $nom): $p = round($r[$k] / $n * 100); ?>
    <div class="row"><span><?= $h($nom) ?></span><div class="bar"><i style="width:<?= $p ?>%"></i></div><b><?= $r[$k] ?> · <?= $p ?>%</b></div>
  <?php endforeach; ?>
  <p><a class="btn" href="?csv=1">Descargar CSV (Excel / Google Sheets)</a> &nbsp; <a href="?salir=1" class="muted">Salir</a></p>
  <div class="scroll"><table><tr><th>Estudiante</th><th>Correo</th><th>Opción</th><th>Fecha</th><th>Cambios</th></tr>
  <?php foreach ($votos as $v): ?><tr><td><?= $h($v['estudiante']) ?></td><td><?= $h($v['correo']) ?></td><td><?= $h(OPCIONES[$v['opcion']] ?? $v['opcion']) ?></td><td><?= $h($v['fecha']) ?></td><td><?= (int)$v['cambios'] ?></td></tr><?php endforeach; ?>
  </table></div>
<?php endif; ?>
</div></body></html>
