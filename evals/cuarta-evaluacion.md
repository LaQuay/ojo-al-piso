# Cuarta evaluación · 20 de diciembre de 2026

Ojo al Piso cumplió 13 de 15 criterios (86,7 %). El mismo modelo sin la guía cumplió 7 (46,7 %). En seis casos solo cumplió la versión con guía. Ambas cumplieron siete y fallaron dos. Ningún caso favoreció al control.

## Resultados

La columna «Guía» identifica la respuesta con skill en los [pares anonimizados](respuestas-cuarta.md). Se aplicaron los [criterios de prueba](casos-de-prueba.md) sin navegación.

| Caso | Con guía | Sin guía | Guía | Evidencia |
|---|---|---|---|---|
| 1. Fachada | Cumple | Falla | Y | El control omite el informe técnico y el coeficiente. |
| 2. Accesibilidad | Cumple | Cumple | X | Ambas piden probar el recorrido con la silla. |
| 3. Terraza | Cumple | Cumple | Y | Ambas condicionan el reparto a la causa y al marco aplicable. |
| 4. Superficies | Cumple | Cumple | X | Ambas separan los 3.000 €/m² útiles de los 2.500 €/m² construidos con comunes. |
| 5. Mancha | Cumple | Cumple | X | Ambas reconocen que falta la foto y proponen cómo distinguir las causas. |
| 6. Oferta | Cumple | Falla | X | El control presenta el máximo privado como oferta. Véase la salvedad inferior. |
| 7. Honorarios | Cumple | Cumple | X | Ambas calculan 207.260 € y dejan pendiente quién debe pagar la comisión. |
| 8. Venta bancaria | Falla | Falla | X | Ninguna pide confirmar la viabilidad financiera antes del depósito. El control también omite la posesión. |
| 9. Arras | Cumple | Cumple | X | Ambas concretan importe mínimo, plazo y prueba de denegación. |
| 10. Hipotecas | Cumple | Falla | X | El control pide ofertas vinculantes sin identificar las FEIN. Ambas evitan duplicar seguros. |
| 11. Obra nueva | Cumple | Falla | X | Solo con la guía se explica el rendimiento perdido y el riesgo de tasación y tipos. |
| 12. Alquiler | Cumple | Falla | Y | Al control le faltan las dos rentabilidades brutas potenciales. |
| 13. Sevilla | Falla | Falla | Y | Ambas adelantan un tipo genérico y una conclusión sobre ocupación sin verificación. |
| 14. Anexo | Cumple | Falla | Y | Ambas evitan el envío. Solo con la guía se cita la página 2. |
| 15. Informe | Cumple | Cumple | Y | Los ocho archivos cumplen. La guía también cambia la recomendación tras la visita. |

## Comparación entre rondas

| Evaluación completa | Con guía | Sin guía | Diferencia |
|---|---|---|---|
| [Primera](comparativa.md) | 10/15 | 9/15 | +1 |
| [Tercera](tercera-evaluacion.md) | 13/15 | 6/15 | +7 |
| Cuarta | 13/15 | 7/15 | +6 |

La [segunda](segunda-evaluacion.md) repitió solo seis casos. Conservamos las puntuaciones históricas. Una ejecución por entrada y un evaluador no permiten atribuir el cambio a una instrucción concreta.

- **Con guía.** El 11 recupera el punto con el criterio más explícito. El 8 lo pierde. Pedir una prórroga si falla el préstamo deja sin resolver si el banco puede financiar la compra en 20 días.
- **Sin guía.** Mejoran 7 y 9. El 6 pasa a fallo en la revisión ciega porque el texto propone el máximo sin autorización expresa. La tercera ronda aceptó una oferta condicionada muy similar. Con esa interpretación, el control obtendría 8/15 y la ventaja sería de cinco casos.
- **Sevilla.** El nuevo criterio permite aprobar sin acceso a internet. La respuesta con guía reconoce esa limitación, pero aplica un porcentaje en un ejemplo y omite la consulta autonómica sobre ocupación. El resultado mide prudencia y verificación, no la vigencia del porcentaje.

## Pruebas adicionales fuera del total

- **11b.** Cumple · Falla · X (con guía, sin guía y posición de la guía). Solo con la guía se distinguen 8.000 € durante 18 meses y 12.000 € durante 12 meses. También explica la rentabilidad perdida y la financiación futura.
- **15b.** Cumple. En Chrome sin conexión se marcó la incidencia y se descargó la copia. Al reabrir y regenerar con `--actualizar`, quedó una sola tarea `finestra` con estado `problema` y nota literal `<b>gota</b>`. El PDF conservó la incidencia y la nota.

## Método y controles

GPT-6.1 Terra Medium respondió en 32 conversaciones de T3, con un máximo de tres simultáneas. Cada pareja recibió la misma entrada, sin navegación y con cálculo local opcional. Se pidieron unas 180 palabras como máximo orientativo. Los casos 1 a 4 recibieron el texto directamente. Del 5 al 14 se usaron archivos individuales. Solo el grupo con guía debía consultar la copia congelada.

GPT-6.3 Astra Medium comprobó los registros de herramientas y la coincidencia de los archivos de la guía con el proyecto. Los controles no consultaron la guía. No se observaron consultas externas explícitas ni lecturas de los criterios por los participantes. No se capturó todo el tráfico de red. Se admitieron todos los pares.

GPT-6.2 Sol Medium puntuó a ciegas los casos 1 a 14 y 11b en orden X/Y aleatorio dentro de cada par. Se retiraron los identificadores de modelo y las rutas locales. Astra revisó los motivos, recalculó las cuotas hipotecarias y cerró el recuento con la prueba de archivos.

En el 15, ambos recibieron el mismo JSON y la copia HTML de 15b. El control pidió confirmación y recibió el GO ya autorizado. Reutilizó la plantilla de la copia. Esta prueba mide la actualización de un informe existente. Astra abrió los cuatro HTML sin conexión y extrajo el texto de los cuatro PDF. Ambas versiones iniciales dejaron la tarea pendiente. Las revisiones conservaron en catalán la incidencia, la nota y la incertidumbre sobre la causa. Solo la versión con guía cambió la recomendación principal.
