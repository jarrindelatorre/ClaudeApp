<?php
// Entrega el comparativo en Excel como descarga (lo usa el botón MIRA MÁS DETALLES).
$archivo = __DIR__ . '/Comparativo-graduacion-2027.xlsx';
if (!is_file($archivo)) {
  http_response_code(404);
  header('Content-Type: text/plain; charset=utf-8');
  echo 'No se encontró el archivo Comparativo-graduacion-2027.xlsx en la misma carpeta que esta página.';
  exit;
}
header('Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet');
header('Content-Disposition: attachment; filename="Comparativo-graduacion-2027.xlsx"');
header('Content-Length: ' . filesize($archivo));
header('Cache-Control: no-cache');
readfile($archivo);
