# Votación del lugar de graduación 2027

- `index.html` + carpeta `img/`: página de comparación con el botón **Votar**. Se suben juntas a tu servidor.
- Los votos se hacen en un formulario de Google y quedan en tu hoja "eleccion ubicacion".

## 1. Crear el formulario (5 minutos, sin código)

1. Entra a forms.google.com y crea un **formulario en blanco**.
2. Título: `Votación: lugar de la graduación 2027`
3. **Pregunta 1**, de tipo *Respuesta corta* y obligatoria:
   `Nombre y apellido del estudiante`
4. **Pregunta 2**, de tipo *Opción múltiple* y obligatoria:
   `¿Dónde prefieres que sea la fiesta de graduación?`
   - `Club Rancho San Francisco (Salón La Candelaria)`
   - `Swissotel Quito (Carla Reyes Event Planner)`
   - `Quinta Laguardia (Carla Reyes Event Planner)`

   En los tres puntos (⋮) de la pregunta, activa **Orden aleatorio de las opciones**.

## 2. Configuración (pestaña Configuración → Respuestas)

- **Recopilar direcciones de correo electrónico** → *Verificadas*
- **Limitar a 1 respuesta** → activado. Pide iniciar sesión con Google, así hay un voto por cuenta.
- **Permitir editar respuestas** → activado. Así cada familia puede cambiar su voto.

## 3. Guardar los votos en tu hoja

En la pestaña **Respuestas**, toca **Vincular con Hojas de cálculo** → **Seleccionar una hoja de cálculo existente** → elige **eleccion ubicacion**. Google crea una pestaña nueva con cada voto: fecha, correo, estudiante y opción.

## 4. Conectar la página

1. En el formulario, toca **Enviar** → ícono de enlace → copia el link.
2. Abre `index.html` con un editor de texto, busca `PEGA_AQUI_EL_LINK_DEL_FORMULARIO` y reemplázalo por ese link, entre las comillas.
3. Sube `index.html` y la carpeta `img/` a tu servidor.

## Durante la votación

- Si dos cuentas votan por el mismo estudiante, aparece repetido en la hoja. Lo ves fácil ordenando por la columna del estudiante.
- Para cerrar la votación: en la pestaña Respuestas del formulario, desactiva **Aceptando respuestas**.
- El conteo está en la pestaña **Respuestas → Resumen** del formulario.
