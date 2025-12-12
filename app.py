from fastapi import FastAPI
import pandas as pd
import os

# 1. Configuración de la API
app = FastAPI(
    title="API de Análisis Cinematográfico",
    description="API local para consultar tendencias, estacionalidad y ROI de películas.",
    version="1.0.0"
)

# 2. Función auxiliar de lectura
def leer_csv(nombre_archivo):
    ruta = os.path.join(os.path.dirname(__file__), nombre_archivo)
    try:
        if os.path.exists(ruta):
            df = pd.read_csv(ruta)
            # Convertimos a lista de diccionarios
            return df.to_dict(orient="records")
        else:
            return {"error": f"Archivo '{nombre_archivo}' no encontrado en el directorio local."}
    except Exception as e:
        return {"error": f"Error leyendo el archivo: {str(e)}"}

# --- ENDPOINTS ---

@app.get("/")
def home():
    return {
        "mensaje": "API Online.",
        "rutas_disponibles": [
            "/tendencias_anuales (annual_trends.csv)",
            "/rendimiento_estacional (seasonal_performance.csv)",
            "/roi_generos (genre_roi.csv)"
        ]
    }

# Endpoint 1: Evolución Anual
@app.get("/tendencias_anuales")
def get_annual_trends():
    """Devuelve la evolución de métricas clave por año (basado en annual_trends.csv)."""
    return leer_csv("annual_trends.csv")

# Endpoint 2: Rendimiento Estacional
@app.get("/rendimiento_estacional")
def get_seasonal_performance():
    """Devuelve el análisis de métricas por mes o temporada (basado en seasonal_performance.csv)."""
    return leer_csv("seasonal_performance.csv")

# Endpoint 3: ROI por Género
@app.get("/roi_generos")
def get_genre_roi():
    """Devuelve la rentabilidad promedio (ROI) desglosada por género (basado en genre_roi.csv)."""
    return leer_csv("genre_roi.csv")