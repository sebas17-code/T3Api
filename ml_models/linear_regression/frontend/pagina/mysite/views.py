import os
import math
import requests
from django.shortcuts import render

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/predecir"
)

def inicio(request):
    contexto = {}

    if request.method == "POST":
        metros = request.POST.get("metros_cuadrados", "").strip()

        try:
            superficie = float(metros)

            if not math.isfinite(superficie) or superficie <= 0:
                raise ValueError

        except ValueError:
            contexto["error"] = "Ingresa una superficie válida mayor que cero."

        else:
            try:
                respuesta = requests.post(
                    API_URL,
                    json={"metros_cuadrados": superficie},
                    timeout=15
                )

                respuesta.raise_for_status()
                datos = respuesta.json()

                precio = float(datos["precio_estimado"])

                contexto["metros_cuadrados"] = metros
                contexto["precio"] = f"{precio:,.0f}".replace(",", ".")
                contexto["moneda"] = datos.get("moneda", "COP")

            except requests.RequestException as error:
                print("ERROR DE CONEXION:", repr(error))

                if error.response is not None:
                    print("DETALLE FASTAPI:", error.response.text)

                contexto["error"] = "Error al comunicarse con la API."

            except (ValueError, KeyError, TypeError) as error:
                print("ERROR PROCESANDO RESPUESTA:", repr(error))
                contexto["error"] = "No se pudo procesar el resultado."

    return render(request, "index.html", contexto)
