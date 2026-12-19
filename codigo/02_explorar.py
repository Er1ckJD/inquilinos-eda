"""02_explorar.py · Tablas y figuras del EDA de inquilinos.

Entrada: datos/procesados/inquilinos_limpio.csv   (lo genera 01_limpiar_datos.py)
Salidas: resultados/tablas/*.csv · resultados/figuras/*.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")          # dibuja en archivos, sin abrir ventanas
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / "datos" / "procesados" / "inquilinos_limpio.csv"
TABLAS = RAIZ / "resultados" / "tablas"
FIGURAS = RAIZ / "resultados" / "figuras"
TABLAS.mkdir(parents=True, exist_ok=True)
FIGURAS.mkdir(parents=True, exist_ok=True)

datos = pd.read_csv(ENTRADA)
AZUL, NARANJA = "#2E86AB", "#F18F01"


def guardar(nombre):
    plt.tight_layout()
    plt.savefig(FIGURAS / nombre, dpi=150)
    plt.close()


# Tabla 1 · Resumen general
resumen = pd.DataFrame({
    "indicador": ["personas", "mediana_edad", "mediana_presupuesto", "correlacion_edad_presupuesto"],
    "valor": [len(datos), datos["edad"].median(), datos["presupuesto_renta"].median(),
              round(datos["edad"].corr(datos["presupuesto_renta"]), 2)],
})
resumen.to_csv(TABLAS / "resumen_general.csv", index=False)

# Tabla 2 · Presupuesto mediano por nivel educativo
por_nivel = datos.groupby("nivel_educativo")["presupuesto_renta"].median().reset_index()
por_nivel.to_csv(TABLAS / "presupuesto_por_nivel.csv", index=False)

# Tabla 3 · Ritmo según horario (% por fila)
ritmo = (pd.crosstab(datos["horario"], datos["ritmo"], normalize="index") * 100).round(1)
ritmo.to_csv(TABLAS / "ritmo_por_horario.csv")

# Figura 1 · Nivel educativo
conteo = datos["nivel_educativo"].value_counts().sort_index()
plt.figure(figsize=(7, 4))
plt.bar(conteo.index, conteo.values, color=AZUL)
plt.title("Nivel educativo"); plt.ylabel("Personas")
guardar("nivel_educativo.png")

# Figura 2 · Edad
plt.figure(figsize=(7, 4))
plt.hist(datos["edad"].dropna(), bins=range(18, 75, 4), color=AZUL, edgecolor="white")
plt.axvline(datos["edad"].median(), color="red", linewidth=2, label="mediana")
plt.title("Edad"); plt.xlabel("Años"); plt.ylabel("Personas"); plt.legend()
guardar("edad_histograma.png")

# Figura 3 · Ritmo según horario
ax = ritmo.plot(kind="bar", stacked=True, color=[NARANJA, AZUL], figsize=(7, 4), rot=0)
ax.set_title("Ritmo según el horario"); ax.set_xlabel(""); ax.set_ylabel("%")
ax.legend(title="Ritmo", bbox_to_anchor=(1, 1))
guardar("ritmo_por_horario.png")

# Figura 4 · Presupuesto por nivel educativo
niveles = sorted(datos["nivel_educativo"].dropna().unique())
grupos = [datos.loc[datos["nivel_educativo"] == n, "presupuesto_renta"].dropna() for n in niveles]
plt.figure(figsize=(7, 4))
plt.boxplot(grupos, tick_labels=niveles)
plt.title("Presupuesto de renta según nivel educativo"); plt.ylabel("Pesos al mes")
guardar("presupuesto_por_nivel.png")

# Figura 5 · Edad y presupuesto
plt.figure(figsize=(7, 4))
plt.scatter(datos["edad"], datos["presupuesto_renta"], s=6, alpha=0.2, color=AZUL)
plt.title(f"Edad y presupuesto (correlación = {resumen['valor'].iloc[3]:.2f})")
plt.xlabel("Años"); plt.ylabel("Pesos al mes")
guardar("edad_vs_presupuesto.png")

print("Tablas:", ", ".join(sorted(p.name for p in TABLAS.glob("*.csv"))))
print("Figuras:", ", ".join(sorted(p.name for p in FIGURAS.glob("*.png"))))
