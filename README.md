# EDA de inquilinos

¿Cómo son las personas que buscan compañero de departamento? Análisis exploratorio de una encuesta de 12,170 respuestas: limpieza de datos, tablas, gráficas y una presentación generada desde el análisis.

Esta carpeta trae **solo lo necesario**: los datos originales, el código y la presentación. Las tablas, las figuras y la presentación en HTML **las genera usted** siguiendo los pasos.

## Contenido

```
inquilinos-eda/
├── README.md                      # este archivo
├── requirements.txt               # librerías y versiones
├── .gitignore
├── datos/crudos/
│   ├── LEEME.md                   # origen y problemas conocidos de los datos
│   └── ds_inquilinos_ruido.csv    # datos originales: NO se modifican
├── codigo/
│   ├── 01_limpiar_datos.py        # crea datos/procesados/inquilinos_limpio.csv
│   ├── 02_explorar.py             # crea resultados/tablas/ y resultados/figuras/
│   └── 03_verificar.py            # compara sus resultados con los esperados
└── presentacion/
    └── presentacion_quarto.qmd    # se convierte en presentacion_quarto.html
```

## Requisitos

- **Python 3.11 o superior** (en una terminal: `python --version` en Windows, `python3 --version` en macOS).
- No necesita instalar nada más: las librerías y Quarto se instalan en el paso 3.

## Pasos

Ejecute **todos los comandos desde la carpeta `inquilinos-eda`** (la que contiene este README).

**1. Abrir la carpeta.** En VS Code: *File → Open Folder → inquilinos-eda* y abra la terminal (*Terminal → New Terminal*).
✔ La terminal muestra la ruta terminando en `inquilinos-eda`.

**2. Crear y activar el entorno virtual.**

| Windows | macOS |
|---|---|
| `python -m venv .venv` | `python3 -m venv .venv` |
| `.venv\Scripts\activate` | `source .venv/bin/activate` |

✔ Aparece `(.venv)` al inicio de la línea. Si cierra la terminal, vuelva a activarlo.

**3. Instalar las librerías** (tarda unos minutos):

```
pip install -r requirements.txt
```
✔ Termina sin mensajes `ERROR`.

**4. Limpiar los datos:**

```
python codigo/01_limpiar_datos.py
```
✔ Muestra `Filas: 12,170 → 12,000` y `Guardado: datos/procesados/inquilinos_limpio.csv`.

**5. Generar tablas y figuras:**

```
python codigo/02_explorar.py
```
✔ Muestra 3 tablas y 5 figuras, que aparecen en `resultados/tablas/` y `resultados/figuras/`.

**6. Verificar los resultados:**

```
python codigo/03_verificar.py
```
✔ Todas las líneas con ✅ y el mensaje `🎉 Todo coincide con los resultados esperados.`

**7. Generar la presentación:**

```
quarto render presentacion/presentacion_quarto.qmd
```
✔ Muestra `Output created: presentacion_quarto.html`. Ábrala con doble clic en `presentacion/presentacion_quarto.html` y avance con las flechas del teclado.

## Resultados esperados

| Resultado | Valor |
|---|---|
| Personas después de limpiar | 12,000 (de 12,170 filas) |
| Mediana de edad | 34 años |
| Mediana de presupuesto de renta | 9,300 pesos al mes |
| Presupuesto mediano: primaria / secundaria / universitaria | 8,000 / 9,000 / 10,000 |
| Madrugadores entre quienes trabajan de mañana | 72.4 % |
| Correlación edad-presupuesto | 0.17 (positiva, débil) |
| Figuras | `nivel_educativo.png`, `edad_histograma.png`, `ritmo_por_horario.png`, `presupuesto_por_nivel.png`, `edad_vs_presupuesto.png` |
| Presentación | `presentacion/presentacion_quarto.html`, 6 diapositivas |

## Si algo falla

| Mensaje | Qué hacer |
|---|---|
| Windows: «la ejecución de scripts está deshabilitada» al activar | Ejecute una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` en PowerShell, o use la terminal *Command Prompt* con `.venv\Scripts\activate.bat` |
| `ModuleNotFoundError: No module named 'pandas'` | El entorno no está activo: repita el paso 2 y luego el 3 |
| `command not found: quarto` o «quarto no se reconoce» | Active el entorno (paso 2) y ejecute `pip install quarto-cli` |
| `FileNotFoundError: ... inquilinos_limpio.csv` | Ejecute primero el paso 4 |
| `can't open file 'codigo/01_limpiar_datos.py'` | No está en la carpeta `inquilinos-eda`: vuelva al paso 1 |
| `StopIteration` al generar la presentación | El archivo `.qmd` debe estar dentro de `inquilinos-eda/presentacion/` |

## Qué subir a GitHub

Todo, **excepto** la carpeta `.venv/` (ya está en `.gitignore`): los datos, el código, los resultados (`datos/procesados/`, `resultados/`) y la presentación en HTML como evidencia de que el proyecto se ejecutó.

## Autoría

Su nombre · Introducción a la Ciencia de Datos · Uso académico.

---

## Presentaciones incluidas

1. **Quarto (`presentacion/presentacion_quarto.qmd` → `presentacion_quarto.html`):** incluye las diapositivas base más dos diapositivas propias con cifras calculadas por Python (*Perfil de convivencia: mascotas y fumadores* y *Edad y presupuesto por nivel educativo*) y notas de presentador (`::: {.notes}`).
   ```bash
   quarto render presentacion/presentacion_quarto.qmd
   ```
2. **Jupyter Slides (`presentacion/presentacion_jupyter.ipynb` → `presentacion_jupyter.slides.html`):** replica el análisis y las dos diapositivas propias con metadatos de Reveal.js (`slide`, `fragment`, `notes`).
   ```bash
   python -m nbconvert presentacion/presentacion_jupyter.ipynb --to slides --no-input
   ```

## Prueba de reproducibilidad

Se clonó el repositorio en una carpeta limpia independiente y se ejecutaron en orden `codigo/01_limpiar_datos.py`, `codigo/02_explorar.py` y `codigo/03_verificar.py` con el entorno virtual del curso. Salida obtenida:

```text
✅ Datos limpios en datos/procesados/
✅ Las 5 figuras en resultados/figuras/
✅ Personas después de limpiar = 12,000  (obtuvo 12,000)
✅ Mediana de edad = 34  (obtuvo 34.0)
✅ Mediana de presupuesto = 9,300  (obtuvo 9,300)
✅ Correlación edad-presupuesto = 0.17  (obtuvo 0.17)
✅ Presupuesto mediano por nivel = 8,000 / 9,000 / 10,000  (obtuvo [8000.0, 9000.0, 10000.0])
✅ Madrugadores entre quienes trabajan de mañana = 72.4 %  (obtuvo 72.4)
✅ Presentación presentacion/presentacion_quarto.html

🎉 Todo coincide con los resultados esperados.
```

Todas las rutas son relativas desde la raíz del proyecto y sin espacios.

*Autor: Erick Jiménez Domínguez · 19 de diciembre de 2026*

**Repositorio en GitHub:** https://github.com/Er1ckJD/inquilinos-eda

