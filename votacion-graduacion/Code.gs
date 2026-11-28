/**
 * Votación del lugar de graduación 2027 — backend en Google Sheets.
 *
 * Pestañas que usa (se crean solas con "Preparar hoja"):
 *   Familias : Código | Estudiante
 *   Votos    : Código | Estudiante | Opción | Fecha | Cambios
 *   Historial: Fecha | Código | Estudiante | Acción | Opción
 *   Config   : Votación abierta (SI/NO)
 */

var OPCIONES = {
  candelaria: 'Club Rancho San Francisco (La Candelaria)',
  swissotel: 'Swissotel Quito (Carla Reyes Event Planner)',
  laguardia: 'Quinta Laguardia (Carla Reyes Event Planner)'
};

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Votación')
    .addItem('Preparar hoja', 'prepararHoja')
    .addItem('Generar códigos faltantes', 'generarCodigos')
    .addToUi();
}

function prepararHoja() {
  var ss = SpreadsheetApp.getActive();
  hoja_(ss, 'Familias', ['Código', 'Estudiante']);
  hoja_(ss, 'Votos', ['Código', 'Estudiante', 'Opción', 'Fecha', 'Cambios']);
  hoja_(ss, 'Historial', ['Fecha', 'Código', 'Estudiante', 'Acción', 'Opción']);
  var c = hoja_(ss, 'Config', ['Votación abierta']);
  if (!c.getRange('A2').getValue()) c.getRange('A2').setValue('SI');
}

function hoja_(ss, nombre, cabecera) {
  var h = ss.getSheetByName(nombre) || ss.insertSheet(nombre);
  if (h.getLastRow() === 0) {
    h.appendRow(cabecera);
    h.getRange(1, 1, 1, cabecera.length).setFontWeight('bold');
    h.setFrozenRows(1);
  }
  return h;
}

/** Pone un código de 6 caracteres a cada estudiante de "Familias" que no tenga uno. */
function generarCodigos() {
  var h = SpreadsheetApp.getActive().getSheetByName('Familias');
  var datos = h.getDataRange().getValues();
  var usados = {};
  datos.forEach(function (r) { if (r[0]) usados[String(r[0]).toUpperCase()] = 1; });
  var abc = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; // sin 0/O ni 1/I/L para evitar confusiones
  for (var i = 1; i < datos.length; i++) {
    if (datos[i][1] && !datos[i][0]) {
      var cod;
      do {
        cod = '';
        for (var k = 0; k < 6; k++) cod += abc.charAt(Math.floor(Math.random() * abc.length));
      } while (usados[cod]);
      usados[cod] = 1;
      h.getRange(i + 1, 1).setValue(cod);
    }
  }
}

function doGet() {
  return json_({ ok: true, msg: 'Servicio de votación activo' });
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var req = JSON.parse(e.postData.contents || '{}');
    var ss = SpreadsheetApp.getActive();
    var codigo = String(req.code || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
    var fam = buscarFamilia_(ss, codigo);
    if (!fam) return json_({ ok: false, error: 'codigo' });

    var votos = ss.getSheetByName('Votos');
    var fila = buscarVoto_(votos, codigo);
    var actual = fila ? votos.getRange(fila, 3).getValue() : null;
    var actualId = idDe_(actual);

    if (req.action === 'login') {
      return json_({ ok: true, familia: fam, voto: actualId, abierta: abierta_(ss), resultados: actualId ? conteo_(votos) : null });
    }

    if (req.action === 'vote') {
      if (!abierta_(ss)) return json_({ ok: false, error: 'cerrada' });
      if (!OPCIONES[req.choice]) return json_({ ok: false, error: 'opcion' });
      var ahora = new Date();
      if (fila) {
        var cambios = Number(votos.getRange(fila, 5).getValue() || 0) + (actualId === req.choice ? 0 : 1);
        votos.getRange(fila, 3, 1, 3).setValues([[OPCIONES[req.choice], ahora, cambios]]);
      } else {
        votos.appendRow([codigo, fam, OPCIONES[req.choice], ahora, 0]);
      }
      ss.getSheetByName('Historial').appendRow([ahora, codigo, fam, fila ? 'cambio' : 'voto', OPCIONES[req.choice]]);
      return json_({ ok: true, familia: fam, voto: req.choice, abierta: true, resultados: conteo_(votos) });
    }
    return json_({ ok: false, error: 'accion' });
  } catch (err) {
    return json_({ ok: false, error: 'servidor' });
  } finally {
    lock.releaseLock();
  }
}

function buscarFamilia_(ss, codigo) {
  if (codigo.length < 4) return null;
  var d = ss.getSheetByName('Familias').getDataRange().getValues();
  for (var i = 1; i < d.length; i++) if (String(d[i][0]).toUpperCase() === codigo) return String(d[i][1]);
  return null;
}

function buscarVoto_(h, codigo) {
  var d = h.getDataRange().getValues();
  for (var i = 1; i < d.length; i++) if (String(d[i][0]).toUpperCase() === codigo) return i + 1;
  return 0;
}

function idDe_(texto) {
  for (var k in OPCIONES) if (OPCIONES[k] === texto) return k;
  return null;
}

function conteo_(h) {
  var d = h.getDataRange().getValues(), r = { total: 0 };
  for (var k in OPCIONES) r[k] = 0;
  for (var i = 1; i < d.length; i++) { var id = idDe_(d[i][2]); if (id) { r[id]++; r.total++; } }
  return r;
}

function abierta_(ss) {
  var c = ss.getSheetByName('Config');
  return !c || String(c.getRange('A2').getValue()).trim().toUpperCase() !== 'NO';
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
