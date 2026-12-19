# Datos crudos

**No modificar estos archivos.** Toda limpieza se hace con código en `codigo/`.

## ds_inquilinos_ruido.csv

- **Qué es:** encuesta de vivienda compartida a personas que buscan compañero de departamento: edad, horario, hábitos, gustos y presupuesto de renta.
- **Origen:** conjunto de datos didáctico del curso Introducción a la Ciencia de Datos (versión «con ruido» del EDA de inquilinos).
- **Tamaño:** 12,170 filas × 21 columnas · codificación UTF-8 · separador coma.
- **Ruido conocido** (se corrige en `codigo/01_limpiar_datos.py`):
  - 150 filas repetidas y 20 personas (`id_inquilino`) repetidas.
  - Nombres de columna con espacios y mayúsculas (`leer `, `Musica_Tipo `).
  - Textos inconsistentes: `si`, `Si`, `SI`, `sí`, ` si`; `ma√±ana` y `mañana`; `reggaetón` y `regueton`.
  - Faltantes disfrazados: vacío, `n/a`, `?`, `-`, `sin dato`.
  - Valores fuera de catálogo: `maestria`, `salsa`.
  - `presupuesto_renta` como texto con `$` y comas (`$12,400`).
  - Valores imposibles: edades de −3 o 250 años, presupuestos de 0 o 950,000, 0 o 24 horas de sueño.
