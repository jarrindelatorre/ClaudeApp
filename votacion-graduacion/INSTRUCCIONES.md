# Votación del lugar de graduación 2027

Sube **todo el contenido de esta carpeta** a la carpeta `aai` de tu servidor (jarrindelatorre.com/aai). El servidor necesita PHP.

| Archivo | Qué hace |
|---|---|
| `index.html` | La página para los padres: cabecera, las 3 opciones con fotos y precios, y la votación. |
| `Comparativo-graduacion-2027.pdf` | El comparativo que se descarga con el botón MIRA MÁS DETALLES. |
| `descargar.php` | Entrega ese PDF como descarga. |
| `votar.php` | Recibe los votos y los guarda. |
| `resultados.php` | Tu página de organizador: conteo, lista de familias que votaron y descarga en CSV. |
| `config.php` | La clave de `resultados.php` y la opción para abrir o cerrar la votación. |
| `fotos/` | Fotos en alta resolución para el carrusel. |
| `datos/` | Aquí se guardan los votos. Está protegida para que nadie la abra desde el navegador. |

## Publicar desde cero (reinicio)

1. En el administrador de archivos de tu hosting, **borra la carpeta `aai` completa** (o todo lo que tiene dentro). Así se eliminan los votos de prueba y los archivos viejos (Excel, fotos de Villavieja).
2. Sube todo el contenido de esta carpeta a una carpeta `aai` nueva.
3. Revisa que la carpeta `datos/` tenga permiso de escritura (755 o 775).
4. Comprueba:
   - https://jarrindelatorre.com/aai/ muestra las 3 opciones.
   - https://jarrindelatorre.com/aai/descargar.php descarga el PDF.
   - https://jarrindelatorre.com/aai/resultados.php pide la clave y muestra "0 familias han votado".

## Durante la votación

- Cada familia escribe el nombre del estudiante y su correo, elige una opción y confirma. Puede cambiar su voto con el mismo nombre y correo.
- Resultados: https://jarrindelatorre.com/aai/resultados.php con la clave de `config.php`.
- Para cerrar la votación: en `config.php` cambia `const VOTACION_ABIERTA = true;` por `false`.
- Historial de cada voto y cambio: `datos/historial.csv` (se baja desde el administrador de archivos).
