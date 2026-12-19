"""01_limpiar_datos.py · Limpia la encuesta de inquilinos.

Entrada: datos/crudos/ds_inquilinos_ruido.csv   (NO se modifica)
Salida:  datos/procesados/inquilinos_limpio.csv
"""
from pathlib import Path

import pandas as pd

# Raíz del proyecto: la carpeta padre de codigo/, sin importar desde dónde se ejecute
RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / "datos" / "crudos" / "ds_inquilinos_ruido.csv"
SALIDA = RAIZ / "datos" / "procesados" / "inquilinos_limpio.csv"

datos = pd.read_csv(ENTRADA, encoding="utf-8")
filas_originales = len(datos)

# 1. Nombres de columnas: sin espacios sobrantes y en minúsculas ("Musica_Tipo " → "musica_tipo")
datos.columns = datos.columns.str.strip().str.lower()

# 2. Duplicados: primero filas idénticas, después personas (id) repetidas
datos = datos.drop_duplicates()
datos = datos.drop_duplicates(subset="id_inquilino")

# 3. Textos: sin espacios, en minúsculas, "sí" → "si" y faltantes disfrazados → NA
FALTANTES = ["", "n/a", "?", "-", "sin dato"]
for col in datos.select_dtypes(include="object").columns:
    datos[col] = datos[col].str.strip().str.lower()
    datos[col] = datos[col].replace({"sí": "si"})
    datos[col] = datos[col].replace(FALTANTES, pd.NA)

# 4. Errores propios de algunas columnas
datos["horario"] = datos["horario"].replace({"ma√±ana": "mañana"})
datos["musica_tipo"] = datos["musica_tipo"].replace(
    {"reggaetón": "reggaeton", "regueton": "reggaeton", "clásica": "clasica", "salsa": pd.NA})
datos["nivel_educativo"] = datos["nivel_educativo"].replace({"maestria": pd.NA})

# 5. Números: el presupuesto trae "$" y comas; luego, valores fuera de rango → NA
datos["presupuesto_renta"] = pd.to_numeric(
    datos["presupuesto_renta"].str.replace(r"[$,]", "", regex=True))
RANGOS = {"edad": (18, 90), "presupuesto_renta": (1000, 50000), "horas_sueno": (3, 12)}
for col, (minimo, maximo) in RANGOS.items():
    datos.loc[~datos[col].between(minimo, maximo), col] = pd.NA

SALIDA.parent.mkdir(parents=True, exist_ok=True)
datos.to_csv(SALIDA, index=False)

print(f"Filas: {filas_originales:,} → {len(datos):,}")
print(f"Guardado: {SALIDA.relative_to(RAIZ)}")
