# Cinematografía — videoclips de la banda

Videos cortos con **realismo fotográfico y situaciones fantásticas**, uno por canción, dividido en **4 partes** publicables por separado.

## Equipo de agentes (`.claude/agents/`)
| Agente | Rol |
|---|---|
| `director` | Asistente de dirección: concepto, biblia visual, división en 4 partes. El usuario es el director y decide. |
| `guionista` | Guion técnico, lista de planos sincronizada con la música y prompts para IA. |
| `plataforma` | Herramientas gratuitas, límites actuales, presupuesto de créditos y flujo de montaje. |

## Flujo por canción
1. Crea `canciones/<cancion>/` copiando `_plantilla/` y añade `letra.md` (letra, duración, BPM, estructura).
2. Pide al **director** los conceptos → eliges uno → divide en 4 partes.
3. El **guionista** escribe `guion.md` con planos y prompts.
4. **Plataforma** escribe `produccion.md`: herramienta por plano y calendario de créditos.
5. Generas los clips, montas en DaVinci Resolve/CapCut sobre la pista y exportas las 4 partes + el video completo.

Ejemplo: *"Usa el agente director con la canción X: aquí va la letra…"*
