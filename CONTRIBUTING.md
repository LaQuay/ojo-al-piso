# Cómo contribuir

Describe la decisión de compra que quieres mejorar y usa un caso ficticio. Indica qué respondió el agente, qué faltó y cómo comprobar la mejora. Evita publicar capturas, contratos, direcciones o datos de operaciones reales.

## Conocimiento y normativa

- Edita la referencia que ya trata el asunto. Reserva [SKILL.md](SKILL.md) para reglas comunes y selección de referencias.
- Para otra comunidad, añade `references/comunidades-autonomas/<nombre>.md`. Usa minúsculas sin tildes y guiones entre palabras. Enlázala desde la tabla de [SKILL.md](SKILL.md).
- Explica qué cambia respecto del marco general, cuándo comprobarlo y qué organismo resuelve la duda. Incluye una fuente oficial directa, jurisdicción, fecha de consulta y vigencia aplicable.
- Si cambia una norma, contrasta el texto consolidado y la disposición publicada. Comprueba transitorios y fecha del hecho antes de modificar el criterio.
- Añade un [caso de evaluación](tests/casos-de-prueba.md) con entrada ficticia, comportamiento esperado, riesgo que detectar, error que evitar y criterio observable.

## Verificación

Ejecuta desde la raíz con Python 3.10 o posterior. Elige rutas nuevas para las salidas.

```sh
python -m unittest discover -s tests -v
mkdir privado
python scripts/generate-report.py examples/ejemplo-datos.json privado/prueba.html --pdf privado/prueba.pdf
python scripts/generate-report.py examples/parcial.json privado/parcial.html
```

1. Comprueba los enlaces internos y el formato de la [especificación Agent Skills](https://agentskills.io/specification). Si dispones de `skills-ref`, ejecuta `skills-ref validate .` desde la carpeta `ojo-al-piso`.
2. Abre ambos informes sin conexión. Revisa móvil, escritorio, teclado, contraste e idioma. Prueba los tres estados y los filtros.
3. Anota `<b>prueba</b>` y descarga una copia. Comprueba que el texto se conserva literalmente al reabrirla, incluso sin almacenamiento local.
4. Prueba [la actualización por identificadores](references/generacion-informe.md). Imprime con un filtro activo y revisa todas las páginas A4, tareas, notas y fuentes.
   Con un informe que tenga fecha de revisión, guarda y abre la copia. Repite el proceso con esa copia. Imprime la segunda copia y comprueba que la fecha de revisión aparece una sola vez en la cabecera.
5. Si cambias la plantilla o los datos, regenera los ejemplos afectados y revisa la captura del README. El generador protege las salidas existentes. Genera en una ubicación nueva y compara antes de sustituir.
6. Indica qué verificaste, con qué entorno y qué quedó pendiente. Incluye solo ejemplos ficticios. Evita añadir dependencias de ejecución.
