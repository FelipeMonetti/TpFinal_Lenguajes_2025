# Mini-API de Análisis Cinematográfico - Trabajo Final Lenguajes 2025

Este proyecto implementa una API REST local para exponer los hallazgos principales del análisis exploratorio de datos (EDA) realizado sobre los datasets **tmdb_5000_movies.csv** y **tmdb_5000_credits.csv**.

## 👥 Integrantes
* Felipe Monetti
* Lucia Marconi

## 📋 Descripción del Proyecto
El objetivo es disponibilizar los resultados estadísticos procesados en el Notebook principal, permitiendo consultar métricas de negocio (ROI, tendencias, estacionalidad) a través de endpoints HTTP en formato JSON.

## ⚙️ Arquitectura y Datos

### 1. Origen de Datos (Input)
El análisis integra información de los dos archivos fuente originales:
* **`tmdb_5000_movies.csv`**: Contiene metadatos como presupuesto, ingresos, duración, promedios de votos y géneros.
* **`tmdb_5000_credits.csv`**: Contiene la información del elenco (cast) y equipo técnico (crew) asociada a cada película.

### 2. Procesamiento y Conexión
* **Notebook:** Los datos de ambos archivos fueron unidos (merge), limpiados y procesados en un entorno interactivo (Jupyter Notebook / Google Colab).
* **Persistencia (Output):** Los resultados del análisis se exportaron a archivos CSV específicos (`annual_trends.csv`, `seasonal_performance.csv`, `genre_roi.csv`).
* **API:** Esta aplicación **FastAPI** lee dichos archivos CSV procesados y los expone como endpoints.

## 🚀 Instrucciones de Ejecución (Local)

### 1. Requisitos Previos
* Tener Python 3.x instalado.
* Ubicarse en la carpeta raíz del proyecto.

### 2. Instalación de Dependencias
Ejecutar el siguiente comando para instalar las librerías necesarias:
```bash
pip install -r requirements.txt

## 🎥 Video Explicativo
Aquí presentamos la defensa del trabajo, el análisis de datos y la demostración de la API:
👉 **[VER VIDEO EN DRIVE](https://drive.google.com/drive/folders/13gndbjLDbRZnB4RBjHDeZcndrfSvRKQp)**