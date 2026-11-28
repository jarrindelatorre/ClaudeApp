# Votación del lugar de graduación 2027

Archivos:
- `index.html`: la página que ven los padres.
- `img/`: 21 fotos, 7 por propuesta.
- `Code.gs`: el script que guarda los votos en Google Sheets.

## 1. Crear la hoja de Google (10 minutos)

1. Crea una hoja nueva en Google Sheets, por ejemplo "Votación graduación 2027".
2. Abre el menú **Extensiones → Apps Script**.
3. Borra lo que aparece, pega todo el contenido de `Code.gs` y guarda con el ícono del disquete.
4. Vuelve a la hoja y recárgala. Aparece un menú nuevo llamado **Votación**.
5. Elige **Votación → Preparar hoja**. Google pide permiso la primera vez; acéptalo con tu cuenta. Se crean las pestañas Familias, Votos, Historial y Config.
6. En la pestaña **Familias**, escribe el nombre de cada estudiante en la columna B, uno por fila, y deja vacía la columna A.
7. Elige **Votación → Generar códigos faltantes**. Cada estudiante recibe un código de 6 caracteres.

## 2. Publicar el script

1. En Apps Script, toca **Implementar → Nueva implementación**.
2. En el engranaje, elige el tipo **Aplicación web**.
3. En "Ejecutar como" elige **Yo**, y en "Quién tiene acceso" elige **Cualquier usuario**.
4. Toca **Implementar** y copia la URL que termina en `/exec`.

## 3. Conectar la página

1. Abre `index.html` con un editor de texto y busca `PEGA_AQUI_LA_URL_DE_APPS_SCRIPT`.
2. Reemplázalo por la URL `/exec`, entre las comillas.
3. Sube `index.html` y la carpeta `img/` a tu servidor, en la misma carpeta.

## 4. Enviar los códigos

Envía a cada familia el link de la página y su código. Ejemplo de mensaje:

> Hola, ya pueden votar por el lugar de la graduación: https://tuservidor.com/votacion/
> El código de su familia es: **K7MPQ2**

## Durante la votación

- La pestaña **Votos** tiene una fila por familia, con su voto actual y cuántas veces lo cambió.
- La pestaña **Historial** registra cada voto y cada cambio, con la fecha.
- Para cerrar la votación, escribe `NO` en la celda A2 de la pestaña **Config**. Para reabrirla, escribe `SI`.
- Si una familia pierde su código, búscalo en la pestaña **Familias**.

## Si cambias el script después

Usa **Implementar → Gestionar implementaciones → editar (lápiz) → Versión: nueva versión**. Así la URL sigue siendo la misma y no hay que tocar `index.html`.

## Para tener en cuenta

- El código es lo único que identifica a una familia. Quien tenga el código puede votar o cambiar el voto de esa familia, así que envíalo solo a esa familia.
- Las familias ven los resultados solo después de votar. Tú ves todo en la hoja en cualquier momento.
