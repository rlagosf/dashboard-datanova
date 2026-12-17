"""Funciones de ejemplo; NO constituye un dashboard terminado."""
from pathlib import Path
import joblib
import pandas as pd

COLUMNAS = ["producto", "canal", "visitas", "promocion", "precio_unitario", "unidades"]

def cargar_modelo(carpeta=None):
    ruta = (Path(carpeta) if carpeta else Path(__file__).resolve().parent) / "modelo_datanova.joblib"
    # Cargar solo el archivo confiable suministrado con el taller.
    return joblib.load(ruta)

def estimar(modelo, datos):
    faltantes = set(COLUMNAS) - set(datos.columns)
    if faltantes:
        raise ValueError(f"Faltan variables: {sorted(faltantes)}")
    if datos[COLUMNAS].isnull().any().any():
        raise ValueError("Existen valores faltantes")
    return modelo.predict(datos[COLUMNAS])

if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    modelo = cargar_modelo(base)
    casos = pd.read_csv(base / "casos_prueba_modelo.csv")
    resultado = estimar(modelo, casos)
    error = abs(resultado - casos["prediccion_referencia"].to_numpy()).max()
    print(f"Error máximo frente a casos de referencia: {error:.6f}")
    assert error < 0.01, "No coincide con los casos de prueba"
    print("Pruebas de inferencia correctas")
