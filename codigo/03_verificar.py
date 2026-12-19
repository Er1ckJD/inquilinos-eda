"""03_verificar.py · Compara sus resultados con los esperados.

Ejecútelo después de 01_limpiar_datos.py y 02_explorar.py (y, si quiere, después de la presentación).
"""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
errores = 0


def revisar(descripcion, correcto, detalle=""):
    global errores
    print(("✅ " if correcto else "❌ ") + descripcion + (f"  ({detalle})" if detalle else ""))
    errores += not correcto


# 1. Archivos generados
limpio = RAIZ / "datos" / "procesados" / "inquilinos_limpio.csv"
revisar("Datos limpios en datos/procesados/", limpio.exists(), "ejecute 01_limpiar_datos.py" if not limpio.exists() else "")
FIGURAS = ["nivel_educativo.png", "edad_histograma.png", "ritmo_por_horario.png",
           "presupuesto_por_nivel.png", "edad_vs_presupuesto.png"]
faltan = [f for f in FIGURAS if not (RAIZ / "resultados" / "figuras" / f).exists()]
revisar("Las 5 figuras en resultados/figuras/", not faltan, f"faltan: {faltan}" if faltan else "")

# 2. Cifras
tablas = RAIZ / "resultados" / "tablas"
if (tablas / "resumen_general.csv").exists():
    r = pd.read_csv(tablas / "resumen_general.csv", index_col="indicador")["valor"]
    revisar("Personas después de limpiar = 12,000", r["personas"] == 12000, f"obtuvo {r['personas']:,.0f}")
    revisar("Mediana de edad = 34", r["mediana_edad"] == 34, f"obtuvo {r['mediana_edad']}")
    revisar("Mediana de presupuesto = 9,300", r["mediana_presupuesto"] == 9300, f"obtuvo {r['mediana_presupuesto']:,.0f}")
    revisar("Correlación edad-presupuesto = 0.17", r["correlacion_edad_presupuesto"] == 0.17, f"obtuvo {r['correlacion_edad_presupuesto']}")
    n = pd.read_csv(tablas / "presupuesto_por_nivel.csv", index_col="nivel_educativo")["presupuesto_renta"]
    revisar("Presupuesto mediano por nivel = 8,000 / 9,000 / 10,000",
            list(n) == [8000, 9000, 10000], f"obtuvo {list(n)}")
    t = pd.read_csv(tablas / "ritmo_por_horario.csv", index_col="horario")
    revisar("Madrugadores entre quienes trabajan de mañana = 72.4 %", t.loc["mañana", "madrugador"] == 72.4,
            f"obtuvo {t.loc['mañana', 'madrugador']}")
else:
    revisar("Tablas en resultados/tablas/", False, "ejecute 02_explorar.py")

# 3. Presentación (opcional hasta el paso 7)
html = RAIZ / "presentacion" / "presentacion_quarto.html"
print(("✅ " if html.exists() else "⏳ ") + "Presentación presentacion/presentacion_quarto.html"
      + ("" if html.exists() else "  (aún no se genera: paso 7 del README)"))

print("\n🎉 Todo coincide con los resultados esperados." if errores == 0 else f"\n⚠️ {errores} revisión(es) no coinciden. Revise los pasos del README.")
