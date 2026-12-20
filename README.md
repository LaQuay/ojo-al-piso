# Ojo al Piso

**Que no se te escape nada antes de comprar.**

Una Agent Skill de código abierto para analizar viviendas, detectar riesgos, revisar documentación, calcular costes y negociar la compra de tu próxima vivienda en España con ayuda de la inteligencia artificial.

## Qué puedes hacer

- Contrastar superficies, anuncios, planos, estado del edificio y documentación.
- Preparar visitas y preguntas para vendedores, agencias, comunidades y profesionales.
- Estimar impuestos, gastos, financiación y coste total de compra, indicando supuestos e incertidumbres.
- Comparar viviendas e hipotecas, preparar ofertas y revisar condiciones de reserva o arras.
- Generar informes HTML y PDF con tareas, notas y comprobaciones pendientes.

Puedes empezar con una duda concreta o aportar municipio, presupuesto y requisitos para un análisis más completo. Comparte solo la información necesaria y confirma las decisiones importantes con profesionales.

## Ejemplo

[**Prueba el informe interactivo en tu navegador**](https://laquay.github.io/ojo-al-piso/)

[Abre el informe de ejemplo en PDF](examples/ejemplo-informe.pdf) · [Descarga el HTML interactivo](examples/ejemplo-informe.html) · [Prueba el ejemplo parcial en catalán](examples/parcial.html)

Una pareja compara tres pisos en Sabadell. El del patio cuesta 228.000 € y tiene ascensor, pero hay tres escalones en el portal. Necesitan entrar sin subir ninguno. Puedes probar el informe sin instalar la skill.

[![Portada del informe ficticio con una imagen del patio generada con IA](examples/vista-previa.png)](examples/ejemplo-informe.pdf)

## Instalación

Una skill es una carpeta de instrucciones que consulta tu asistente de IA. En GitHub, elige **Code → Download ZIP**, descomprime el archivo y llama a la carpeta `ojo-al-piso`. Dentro deben quedar `SKILL.md`, `references/`, `assets/` y `scripts/`.

Si prefieres usar Git, ejecuta este comando.

```sh
git clone https://github.com/LaQuay/ojo-al-piso.git
```

Coloca la carpeta en la ruta de tu asistente, dentro del proyecto.

| Agente | Ruta relativa al proyecto |
|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/ojo-al-piso/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/ojo-al-piso/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/ojo-al-piso/` |

Abre una sesión nueva y prueba «Usa ojo-al-piso para preparar mi primera visita a un ático con terraza».

## Lleva el informe a la visita

En el ejemplo, prueba la entrada lateral. Marca un problema, escribe «También hay un escalón» y guarda una copia. Pregunta al asistente «Necesitamos acceso sin escalones. ¿Qué cambia después de la visita?». El HTML guarda tus notas y el asistente revisa la recomendación.

Usa datos ficticios en la demo. Para probarla sin conexión, pulsa **Guardar copia HTML** y abre la descarga en tu navegador. Algunos visores de móvil o mensajería bloquean JavaScript.

1. Marca una comprobación como conforme o con problema, filtra las pendientes y añade notas.
2. Pulsa **Guardar copia HTML** y vuelve a abrir la descarga para continuar. También puedes guardar en el navegador si lo permite.
3. Devuelve la copia al agente para actualizar el análisis. Una tarea revisada puede seguir teniendo un problema.
4. Usa **Imprimir / PDF** para compartir una versión estática con todas las tareas y notas.

### Genera tu propio informe

Necesitas Python 3.10 o posterior, sin paquetes adicionales. Desde la raíz del repositorio, crea `privado/` una sola vez. Git ignora esa carpeta. Elige nombres de salida nuevos.

```sh
mkdir privado
python scripts/generate-report.py examples/ejemplo-datos.json privado/visita.html --pdf privado/visita.pdf
python scripts/generate-report.py examples/parcial.json privado/visita-parcial.html
```

El código de salida es `0` si se generan todos los archivos solicitados, `1` si falla la validación o la generación principal y `2` si solo falla el PDF solicitado. En ese caso conserva el HTML e imprímelo en A4. Para automatizar el PDF necesitas Chromium, Chrome o Edge. Consulta la [guía de generación y actualizaciones](references/generacion-informe.md).

## Alcance y límites

La skill se centra en la compra residencial en España. Incluye un [marco estatal](references/normativa-espana.md) y una [guía específica de Cataluña](references/comunidades-autonomas/cataluna.md). Para otras comunidades, el agente debe consultar fuentes autonómicas y municipales vigentes.

Puedes conversar y pedir informes en español, catalán, gallego, euskera o inglés. Por defecto se usa español. Sin navegación, el agente debe indicar qué precios, normas o impuestos no ha podido confirmar. Si no puede leer un anuncio o imágenes, aporta un extracto o descripción.

El informe es orientativo y no sustituye una inspección, tasación ni asesoramiento jurídico, fiscal o financiero.

## Privacidad

Ojo al Piso no tiene servidor ni telemetría propios. El proveedor de IA puede tratar lo que compartas según sus condiciones. Antes de subir documentos, oculta nombres, firmas, identificadores, direcciones y datos bancarios.

Guarda tus informes fuera del repositorio o en `privado/`. La copia incluye notas e imágenes. Para compartirla, pide otra versión sin ahorros, presupuesto máximo, estrategia de negociación, notas ni datos personales innecesarios.

## Cómo se ha probado

Los 15 casos de desarrollo ayudaron a ajustar la skill. Para comprobar cómo respondía a preguntas nuevas, fijamos cinco casos ficticios y sus criterios antes de empezar. Congelamos la versión y ejecutamos cada consulta una vez con la skill y otra sin ella, en sesiones separadas de GPT-6.1 Terra Medium, sin navegación.

GPT-6.2 Sol Medium evaluó las respuestas sin conocer la variante. Cumplieron los criterios 5 de 5 con la skill y 4 de 5 sin ella. En el caso del garaje, la respuesta sin skill omitió comprobar si la plaza figuraba en la compraventa.

El evaluador aceptó «aclara por escrito qué incluye el precio» como comprobación de la inclusión de la plaza. Una sola diferencia en cinco casos no demuestra una ventaja general ni garantiza la exactitud jurídica.

Después de la evaluación corregimos el tratamiento de notas borradas, la fecha de impresión y el destacado de costes. No repetimos los casos.

## Colabora

Consulta [cómo contribuir](CONTRIBUTING.md) y los [casos ficticios de prueba](tests/casos-de-prueba.md). Puedes proponer una mejora a partir de una pregunta que el agente haya resuelto mal.

Marc Vila (LaQuay) · [Licencia MIT](LICENSE)
