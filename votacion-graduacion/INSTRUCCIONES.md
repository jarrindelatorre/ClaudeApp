# Votación del lugar de graduación 2027

Sube **toda esta carpeta** a tu servidor tal como está. El servidor necesita PHP, que casi todos los hostings tienen.

| Archivo | Qué hace |
|---|---|
| `index.html` | La página para los padres: las 3 opciones con fotos, precios y votación. Las fotos van dentro del archivo. |
| `votar.php` | Recibe los votos y los guarda. |
| `resultados.php` | Tu página de organizador: conteo, lista de votos y descarga para Excel o Google Sheets. |
| `config.php` | Tu clave y la opción para abrir o cerrar la votación. |
| `Comparativo-graduacion-2027.xlsx` | El Excel con el comparativo de las 3 opciones. |
| `descargar.php` | Entrega ese Excel como descarga al tocar MIRA MÁS DETALLES. |
| `fotos/` | Fotos en alta resolución para el carrusel. Si falta, el carrusel muestra las fotos pequeñas. |
| `datos/` | Aquí se guardan los votos. Está protegida para que nadie la abra desde el navegador. |

## Antes de subir (1 minuto)

Abre `config.php` con un editor de texto y cambia `cambia-esta-clave` por una clave tuya. Esa clave protege `resultados.php`.

## Uso

- Envía a los padres el link de la carpeta, por ejemplo `https://tuservidor.com/votacion/`.
- Cada familia escribe el nombre del estudiante y su correo, elige una opción y **confirma** su voto.
- Para **cambiar el voto** se usa el mismo nombre y el mismo correo. Si alguien intenta votar por el mismo estudiante con otro correo, la página no lo deja.
- Para ver los resultados entra a `https://tuservidor.com/votacion/resultados.php` con tu clave. El botón **Descargar CSV** baja un archivo que se abre en Excel o Google Sheets; en Sheets usa *Archivo → Importar*.
- Para **cerrar la votación**, en `config.php` cambia `const VOTACION_ABIERTA = true;` por `false` y vuelve a subir ese archivo.

## Si algo no funciona

- **Sale "No se pudo conectar con el servidor":** el hosting no tiene PHP o los archivos no están en la misma carpeta.
- **No se guardan los votos:** la carpeta `datos/` necesita permiso de escritura (755 o 775). Se cambia desde el administrador de archivos del hosting.
