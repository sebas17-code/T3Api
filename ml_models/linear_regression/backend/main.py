
from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
from pathlib import Path
import numpy as np

app = FastAPI()

# Cargar el modelo entrenado
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "linear_model.joblib"

model = joblib.load(MODEL_PATH)


# Modelo de datos
class Vivienda(BaseModel):
    metros_cuadrados: float = Field(gt=0)


# Endpoint 1: Health
@app.get("/health")
def health():
    return {
        "estado": "API funcionando correctamente",
        "modelo_cargado": True
    }


# Endpoint 2: Predecir precio
@app.post("/predecir")
def predecir_precio(vivienda: Vivienda):

    datos = np.array([[vivienda.metros_cuadrados]])

    prediccion = model.predict(datos)

    precio = float(prediccion[0])

    return {
        "metros_cuadrados": vivienda.metros_cuadrados,
        "precio_estimado": round(precio, 2),
        "moneda": "COP"
    }
