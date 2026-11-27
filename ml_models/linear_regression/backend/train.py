import joblib
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# predecir precios de viviendas segun la superficie en m2

# Datos de entrenamiento X y Y
x = np.array([[70],[80],[90],[100],[110],[120],[130],[140],[150]])

y = np.array([420000000, 800000000, 900000000, 1500000000, 1800000000, 2100000000 , 2400000000, 2700000000, 3000000000]) # precio pesos colombianos

#entrenar el modelo de regresion lineal
model = LinearRegression()
model.fit(x,y)

# #predicciones de prueba 
# y_pred = model.predict(x)

# #imprimir coeficientes del modelo
# print("coeficiente de regresion:",model.coef_)
# print("termino independiente:",model.intercept_)

# #Graficar datos reales
# plt.scatter(x,y, color='red', label='Datos reales')

# #Graficar la linea de regresion 
# plt.plot(x,y, color='blue', label='Linea de regresion')

# #Agregar etiquetas y titulo 
# plt.xlabel('Superficie (m2)')
# plt.ylabel('Precio (COP)')
# plt.title('Regresion Lineal: precio de viviendas segun la superficie')
# plt.legend()
# plt.grid(True)

# #Mostrar la grafica
# plt.show()

#guardar(Serializar) el modelo en un archivo
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model/linear_model.joblib"

joblib.dump(model, MODEL_PATH)