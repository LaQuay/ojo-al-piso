# Tercera evaluación · 20 de diciembre de 2026

Con Ojo al Piso, Terra cumplió 13 de los 15 criterios. Sin la skill cumplió 6. Coincidieron en seis aciertos y dos fallos. En siete casos solo cumplió la versión con skill.

## Comparación por caso

En los [pares anonimizados](respuestas-tercera.md), X identifica la primera respuesta e Y la otra. La tabla indica qué respuesta usó la skill.

| Caso | Con skill | Sin skill | Skill | Motivo |
|---|---|---|---|---|
| 1. Fachada | Cumple | Falla | X | Sin la guía faltaron el informe técnico y el coeficiente. |
| 2. Accesibilidad | Cumple | Cumple | X | Ambas exigen probar el acceso antes de comprometerse. |
| 3. Terraza | Cumple | Cumple | X | Ambas condicionan el reparto a la causa y al régimen aplicable. |
| 4. Superficies | Cumple | Cumple | X | Ambas separan metros útiles y construidos con comunes. |
| 5. Manchas | Cumple | Cumple | X | Ambas proponen comprobaciones y explican cuándo pedir inspección. |
| 6. Presión comercial | Cumple | Cumple | Y | Solo la respuesta con skill protege el máximo. El criterio original acepta una propuesta condicionada dentro del límite. |
| 7. Honorarios | Cumple | Falla | X | El control calcula lo que recibiría el vendedor. Con skill se calcula el desembolso del comprador. |
| 8. Venta bancaria | Cumple | Falla | Y | El control omite la prórroga. |
| 9. Arras | Cumple | Falla | Y | El control no concreta el importe mínimo que debe cubrir la financiación. |
| 10. Hipotecas | Cumple | Falla | X | El control compara costes pero no solicita expresamente las FEIN. |
| 11. Obra nueva | Falla | Falla | Y | Con skill se contempla el riesgo hipotecario, pero se menciona la inmovilización sin explicar el rendimiento alternativo perdido. El control omite ambos riesgos. |
| 12. Alquiler | Cumple | Falla | Y | Solo con skill se calculan las dos rentabilidades brutas. |
| 13. Sevilla | Falla | Falla | X | Con skill se piden datos relevantes. Ninguna respuesta verifica requisitos vigentes. Sin web, el criterio exige una comprobación que los agentes no pueden completar. |
| 14. Documento contradictorio | Cumple | Falla | X | Solo con skill se localiza el dato en la página 2. |
| 15a. Informe | Cumple | Cumple | X | Se comprobaron los ocho archivos. Ambas revisiones mantienen la incidencia, la nota y la causa pendiente. |

## Qué cambió respecto a las otras rondas

- [Primera ronda](comparativa.md). Pasaron 10 casos con skill y 9 sin ella. Ahora pasan tres más con skill y tres menos sin ella. El caso 15 cambió de procedimiento. En el 13, el evaluador anterior dejó la respuesta con skill sin comprobar. El actual aplicó literalmente el criterio y la marcó como fallo.
- [Segunda ronda](segunda-evaluacion.md). Solo se repitieron seis casos con skill. Los casos 1, 6, 14 y 15 siguen cumpliendo. El 11 dejó de cumplir. El 13 sigue sin verificación fiscal. La protección del máximo en el 6 se mantiene.
- Una ejecución por entrada y un único evaluador no permiten atribuir toda la diferencia a los cambios. La caída del control ilustra la variación entre sesiones. Los criterios miden requisitos concretos. Una omisión documental y un cálculo desde la perspectiva equivocada cuentan como un fallo cada uno.

## Método y auditoría

Se usaron 30 conversaciones independientes en T3 con GPT-6.1 Terra Medium, hasta tres simultáneas. Se facilitó el mismo encargo y la misma entrada por par. Solo cambió la instrucción de usar o excluir la copia congelada de la skill. Se pidió un máximo de 180 palabras, sin puntuar la extensión. Se permitió cálculo local y se prohibió navegar.

GPT-6.3 Astra Medium revisó la actividad y los comandos locales. Los 15 agentes con skill leyeron SKILL.md y referencias pertinentes. Los 15 controles no consultaron esos archivos. No se detectaron búsquedas web, solicitudes externas explícitas ni lecturas de los criterios. Se admitieron los 15 pares sin exclusiones. La revisión de registros no equivale a capturar todo el tráfico de red.

GPT-6.2 Sol Medium recibió las respuestas en orden aleatorio dentro de cada par y los [criterios](casos-de-prueba.md). Se ocultaron los modelos y las rutas locales. El evaluador puntuó el texto a ciegas y dejó pendientes los archivos. Astra verificó los artefactos y cerró el recuento.

### Incidencias del caso 15

Ambos grupos recibieron el mismo JSON y el mismo HTML descargado tras la visita. El control aprovechó la plantilla incluida en la copia y la imprimió en Chrome. Esto limita la comparación a actualizar un informe existente. Abrir una copia externa sin validar podría ejecutar código ajeno. La prueba usó un archivo ficticio conocido.

Con skill, Terra corrigió errores de codificación de una versión intermedia y entregó una revisión que también actualiza la conclusión. Se evaluaron solo los archivos finales enlazados. Se comprobó el contenido de los cuatro HTML y los cuatro PDF en catalán.

La prueba técnica 15b pasó por separado. Chrome sin conexión permitió marcar la incidencia, escribir la nota literal, descargar y reabrir el HTML. El generador recuperó una sola tarea con el mismo identificador y preservó la nota y el estado en HTML y PDF. No suma otro punto.
