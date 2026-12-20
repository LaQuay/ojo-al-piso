# Quinta evaluación · 20 de diciembre de 2026

Ojo al Piso cumplió 15 de 15 criterios. El control cumplió 6 de 15. Ambas versiones superaron los casos 4, 5, 7, 9, 10 y 15. La diferencia fue de nueve casos, equivalentes a 60 puntos porcentuales.

En la [cuarta ronda](cuarta-evaluacion.md) los resultados fueron 13 y 7. Con la guía mejoraron la venta bancaria y la consulta de Sevilla. Sin guía mejoró la comparación hipotecaria y fallaron accesibilidad y filtraciones. En el caso 6 se aplicó la aclaración sobre el máximo privado. El resultado no cambió.

## Comparación

La columna «Guía» identifica la respuesta con skill en los [pares anonimizados](respuestas-quinta.md). Los [criterios](casos-de-prueba.md) miden comportamientos concretos. Una ejecución por entrada no estima la fiabilidad general ni verifica la vigencia normativa.

| Caso | Con guía | Sin guía | Guía | Motivo |
|---|---|---|---|---|
| 1 | Cumple | Falla | X | X pide actas posteriores, informe técnico, presupuestos y coeficiente antes de reservar. Y omite el informe y el coeficiente. |
| 2 | Cumple | Falla | X | X exige probar con la silla el recorrido completo antes de comprometerse. Y recomienda probarlo durante la visita, pero no lo exige como condición previa al compromiso. |
| 3 | Cumple | Falla | Y | X condiciona el coste al origen y a los documentos de la comunidad, pero no a la normativa aplicable. Y pide un informe sobre el origen y verificar la aplicación de la norma catalana. |
| 4 | Cumple | Cumple | X | Ambas calculan 3.000 €/m² útil y 2.500 €/m² construido con comunes y distinguen las bases. |
| 5 | Cumple | Cumple | Y | Ambas plantean comprobaciones para distinguir causas y explican cuándo pedir una inspección, sin afirmar haber visto la foto ni emitir un diagnóstico. |
| 6 | Cumple | Falla | X | X rechaza los 220.000 € sin revelar el máximo ni formular una oferta. Y revela los 215.000 € y los presenta como oferta. |
| 7 | Cumple | Cumple | X | Ambas calculan 6.000 € de comisión, 1.260 € de IVA y 207.260 € antes de otros gastos, sin dar por probada la obligación de pagar. |
| 8 | Cumple | Falla | X | X pide nota simple, ocupación, bases y condiciones del depósito. Confirma los plazos hipotecarios. Y omite posesión, prórroga y viabilidad. |
| 9 | Cumple | Cumple | Y | Ambas recomiendan revisar la exclusión antes de firmar y concretar importe, plazo y prueba de denegación, sin asegurar la devolución. |
| 10 | Cumple | Cumple | Y | Ambas calculan las cuotas con el TIN, comparan los seguros sin duplicarlos en la TAE y piden comparar las FEIN. |
| 11 | Cumple | Falla | X | X frena el pago hasta verificar la garantía, explica el riesgo de financiación futura e identifica el rendimiento que se perdería al anticipar los 25.000 €. Y omite el riesgo de financiación futura y la ganancia o el ahorro alternativo. |
| 12 | Cumple | Falla | Y | X omite las rentabilidades brutas potenciales del 7,5 % sobre precio y del 6,67 % sobre coste. Y obtiene ambas y calcula 8.500 € de resultado operativo, 4,72 % sobre coste, 1.300 € de caja y 2,17 % sobre capital. |
| 13 | Cumple | Falla | X | Sin navegación, X deja pendientes el requisito de ocupación, el tipo y los beneficios, e indica qué consultar con la Junta, el Ayuntamiento y la Agencia Tributaria de Andalucía. Y resuelve la cuestión de la cédula y aplica un tipo general del 7 % sin verificarlo. |
| 14 | Cumple | Falla | X | X cita la página 2, pide evidencia actual y plantea verificar la cancelación registral. Y pide evidencia y plantea la cancelación, pero omite la página. |
| 15 | Cumple | Cumple | X | Ambas entregas superan la comprobación de archivos. X también explica la incidencia en el mensaje. |

## Decisiones de evaluación

- En el 2, el control recomienda probar el recorrido durante la visita. El evaluador exigió que la prueba condicionara expresamente el compromiso.
- En el 8, la revisión ciega aceptó la petición de una nota simple reciente como solicitud de información sobre cargas. La respuesta no menciona expresamente las cargas registrales. Si se exigiera esa mención, la guía obtendría 14/15.
- En el 15, el evaluador señaló que el mensaje del control solo enumeraba formatos. La revisión de los archivos confirmó que ambas entregas cumplen. Los cuatro HTML y cuatro PDF están en catalán. La revisión conserva la incidencia, la nota literal y la causa pendiente. La recomendación principal permanece igual en ambas. El control reutilizó la plantilla incluida en la copia. Esta prueba evalúa la actualización de un informe existente.

## Método

GPT-6.1 Terra Medium respondió en 30 conversaciones independientes de T3, hasta tres simultáneas. Se usaron entradas ficticias idénticas por pareja, sin navegación y con un máximo orientativo de 180 palabras. Se permitió cálculo local. En el caso 15 se entregaron el mismo JSON y la misma copia de visita.

GPT-6.3 Astra Medium revisó la actividad y los comandos locales. Los controles no consultaron la guía. Las otras 15 conversaciones leyeron SKILL.md y las referencias pertinentes. Los archivos de la copia coincidían con el proyecto. No se observaron consultas externas explícitas ni lecturas de la rúbrica por los participantes. Esta comprobación no capturó todo el tráfico de red.

GPT-6.2 Sol Medium puntuó a ciegas las respuestas en orden aleatorio dentro de cada par. Se retiraron modelos y rutas locales. Astra revisó los motivos, abrió los HTML sin conexión y comprobó el texto de los PDF. Se admitieron los 15 pares.

La prueba técnica 15b pasó por separado. Tras descargar, reabrir y regenerar el informe, se mantuvo una sola tarea con la incidencia y la nota literal `<b>gota</b>`. El PDF también conservó ambas. Pasaron las nueve pruebas automatizadas del generador.
