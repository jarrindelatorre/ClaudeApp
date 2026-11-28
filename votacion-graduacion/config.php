<?php
// ===== Configuración de la votación =====

// Cambia esta clave antes de subir: protege la página de resultados.
const CLAVE_ADMIN = 'cambia-esta-clave';

// true = votación abierta, false = cerrada (nadie puede votar ni cambiar su voto).
const VOTACION_ABIERTA = true;

const OPCIONES = [
  'candelaria' => 'Club Rancho San Francisco (Salón La Candelaria)',
  'swissotel'  => 'Swissotel Quito (Carla Reyes Event Planner)',
  'laguardia'  => 'Quinta Laguardia (Carla Reyes Event Planner)',
  'villavieja' => 'Villavieja',
];

const ARCHIVO_VOTOS = __DIR__ . '/datos/votos.json';
const ARCHIVO_HISTORIAL = __DIR__ . '/datos/historial.csv';

function clave_familia(string $s): string {
  $s = trim(preg_replace('/\s+/u', ' ', $s));
  $s = mb_strtolower($s, 'UTF-8');
  $t = @iconv('UTF-8', 'ASCII//TRANSLIT', $s);
  return $t !== false && $t !== '' ? preg_replace('/[^a-z0-9 ]/', '', $t) : $s;
}

function conteo(array $votos): array {
  $r = ['total' => 0];
  foreach (OPCIONES as $k => $_) $r[$k] = 0;
  foreach ($votos as $v) if (isset($r[$v['opcion']])) { $r[$v['opcion']]++; $r['total']++; }
  return $r;
}
