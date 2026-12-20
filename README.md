# Ojo al Piso

**Versión 1.0** · Una herramienta de código abierto para preparar visitas, comparar costes y decidir qué comprobar antes de comprar vivienda en España.

> «El piso tiene ascensor, pero hay tres escalones en el portal. La agencia dice que se puede entrar por el garaje. ¿Qué compruebo antes de reservar?»

Pide al agente que prepare la segunda visita. Tendrás una lista concreta para recorrer el acceso, medir el paso y
confirmar quién puede usarlo. Si la entrada sin escalones es imprescindible, esa prueba puede decidir la compra.

Una *Agent Skill* es una carpeta de instrucciones, guías y herramientas que tu asistente de IA consulta cuando las
necesita. Ojo al Piso reúne las preguntas que suele hacer falta resolver entre el primer anuncio y la escritura.

[Ver el ejemplo en PDF](examples/ejemplo-informe.pdf) · [Descargar el HTML interactivo](examples/ejemplo-informe.html) · [Probar un caso parcial en catalán](examples/parcial.html)

[![El piso del patio. Portada del informe ficticio con imagen ilustrativa y estimaciones de compra](examples/vista-previa.png)](examples/ejemplo-informe.pdf)

## Prueba una segunda visita

Una pareja compara tres pisos en Sabadell. El del patio cuesta 228.000 €. Necesitan llegar a casa sin subir escalones.

1. Abre el [informe de cuatro páginas](examples/ejemplo-informe.pdf). Compara cuánto ahorro quedaría si el banco financiara el 75 % en vez del 80 %.
2. Descarga y abre el [HTML interactivo](examples/ejemplo-informe.html). Marca un problema en la entrada lateral y apunta «También hay un escalón».
3. Descarga la copia y vuelve a abrirla. Comprueba que conserva tu nota.
4. Pasa la copia a tu asistente con Ojo al Piso y pregunta «Necesitamos acceso sin escalones. ¿Qué cambia después de la visita?».

La respuesta debería reconsiderar la segunda visita y pedir una alternativa accesible antes de seguir. El HTML guarda tus observaciones. El asistente revisa la recomendación.

Todos los datos del ejemplo son ficticios. La imagen del patio se generó con IA. Para una consulta breve, prueba el [informe parcial en catalán](examples/parcial.html).

## Qué puedes preguntarle

- «El anuncio dice 91 m² y el plano marca 76. ¿Qué superficie uso para comparar precios?»
- «El acta habla de rehabilitar la fachada. ¿Qué pregunto si todavía no hay derrama?»
- «Tengo dos hipotecas. ¿Cuánto me cuesta cada una al año si incluyo seguros y bonificaciones?»
- «La agencia me pide subir mi oferta hoy. Ayúdame a responder sin pasarme de presupuesto».
- «El banco me da veinte días para firmar. Revisa las condiciones de devolución del depósito».
- «Compramos sobre plano. ¿Qué documentación pedimos antes del siguiente pago?»
- «Prepara un informe de visita en gallego. Marca lo que todavía no sabemos».

Puedes empezar con una sola duda. Para un análisis completo, añade municipio, tipo de compra, presupuesto aproximado y
requisitos imprescindibles. Comparte únicamente la información necesaria.

## Instalación

Descarga el repositorio y coloca su contenido en una carpeta llamada `ojo-al-piso` dentro del directorio de skills de tu
agente. Comprueba que `SKILL.md` quede justo dentro de esa carpeta, junto a `references/`, `assets/` y `scripts/`.

Si usas Git, puedes obtener una copia con este comando.

```sh
git clone https://github.com/LaQuay/ojo-al-piso.git
```

Para utilizarla en un proyecto concreto, copia la carpeta en una de estas ubicaciones relativas a la raíz del proyecto.

| Agente y documentación oficial                        | Ubicación final                         |
|-------------------------------------------------------|-----------------------------------------|
| [Codex](https://developers.openai.com/codex/skills/)  | `.agents/skills/ojo-al-piso/SKILL.md`   |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/ojo-al-piso/SKILL.md`   |
| [OpenCode](https://opencode.ai/docs/skills/)          | `.opencode/skills/ojo-al-piso/SKILL.md` |

Abre el proyecto en una sesión nueva. Prueba «Usa ojo-al-piso para preparar mi primera visita a un ático con terraza».
Las rutas proceden de la documentación de cada agente. Falta validar la instalación de extremo a extremo en cada uno.

## Lleva el informe a la visita

Descarga el [archivo HTML de ejemplo](examples/ejemplo-informe.html) desde GitHub y ábrelo en el navegador. Si ves
código, usa **Download raw file**. El informe funciona sin conexión. Algunos visores de móvil o mensajería bloquean
JavaScript.

1. Marca una comprobación como conforme o con problema. Filtra las pendientes y añade notas.
2. Pulsa **Guardar copia HTML** y vuelve a abrir la descarga para continuar. También puedes guardar en el navegador si
   lo permite.
3. Devuelve la copia al agente para actualizar el análisis. Una tarea revisada puede seguir teniendo un problema.
4. Usa **Imprimir / PDF** para compartir una versión estática con todas las tareas y notas.

### Genera tu propio archivo

Para generar informes necesitas Python 3.10 o posterior, sin paquetes adicionales. Ejecuta desde la raíz del repositorio
y elige nombres de salida nuevos.

```sh
python scripts/generate-report.py examples/ejemplo-datos.json visita.html --pdf visita.pdf
python scripts/generate-report.py examples/parcial.json visita-parcial.html
```

Abre `visita.html` con un navegador. Para el PDF automático hace falta Chromium, Chrome o Edge instalado y detectable.
Si falta, imprime el HTML en A4 y elige guardar como PDF. Consulta
la [guía del formato y las actualizaciones](references/generacion-informe.md).

## Alcance y límites

La skill cubre la compra residencial en España. Incluye un [marco estatal](references/normativa-espana.md) y
una [guía específica de Cataluña](references/comunidades-autonomas/cataluna.md). Para otras comunidades, el agente debe
consultar fuentes autonómicas y municipales vigentes. La cobertura territorial aún requiere pruebas reales.

Puedes conversar y pedir informes en español, catalán, gallego, euskera o inglés. Por defecto se usa español.

Sin navegación, el agente debe señalar qué precios, normas o impuestos no ha podido confirmar. Si no puede ver el
anuncio o leer imágenes, aporta un extracto o descripción. Sin ejecución de scripts, puedes generar los archivos
localmente.

Contrasta las decisiones importantes con un profesional. Un informe orientativo no sustituye una inspección, una
tasación ni el asesoramiento jurídico, fiscal o financiero.

## Privacidad

Ojo al Piso no tiene servidor ni telemetría propios. El proveedor de IA puede tratar lo que compartas según sus
condiciones. Antes de subir un documento, oculta nombres, firmas, identificadores, direcciones y datos bancarios.

Guarda los informes personales fuera del repositorio. La copia descargada incluye las notas y las imágenes integradas.
Evita guardar en equipos compartidos y revisa el contenido antes de enviarlo.

## Colabora

Consulta [cómo contribuir](CONTRIBUTING.md) y los [15 casos ficticios](tests/casos-de-prueba.md). Puedes proponer una
mejora a partir de una sola pregunta que el agente haya resuelto mal.

Marc Vila (LaQuay) · [Licencia MIT](LICENSE)
