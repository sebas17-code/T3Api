# T3ML — Machine Learning, procesamiento de datos y visión por computador

Repositorio académico que reúne ejercicios de preparación de datos y dos aplicaciones de Machine Learning: una solución de **regresión lineal para estimar precios de vivienda** y una aplicación de **detección facial en tiempo real** mediante OpenCV.

<p align="left">
  <a href="https://t3api-frontend.vercel.app/"><img alt="Computer Vision frontend" src="https://img.shields.io/badge/Computer%20Vision-Vercel-black?logo=vercel"></a>
  <a href="https://tapi3-production.up.railway.app/docs"><img alt="Regression API" src="https://img.shields.io/badge/Regression%20API-Railway-7B2FF7?logo=railway"></a>
  <a href="https://t3appi.streamlit.app/"><img alt="Regression API" src=""></a>
</p>

> **Repositorio:** [sebas17-code/T3Api](https://github.com/sebas17-code/T3Api)  
> **Rama principal:** `main`  
> **Stack principal:** Python · FastAPI · Django · scikit-learn · OpenCV · Channels · Daphne · HTML · CSS · JavaScript

---

## Tabla de contenido

- [1. Aplicaciones publicadas](#1-aplicaciones-publicadas)
- [2. Descripción del repositorio](#2-descripción-del-repositorio)
- [3. Estructura de carpetas](#3-estructura-de-carpetas)
- [4. Módulo Data Load](#4-módulo-data-load)
- [5. Proyecto de regresión lineal](#5-proyecto-de-regresión-lineal)
- [6. Proyecto Computer Vision](#6-proyecto-computer-vision)
- [7. Herramientas y tecnologías](#7-herramientas-y-tecnologías)
- [8. Ejecución local](#8-ejecución-local)
- [9. Variables de entorno para producción](#9-variables-de-entorno-para-producción)
- [10. Despliegue](#10-despliegue)
- [11. Git y mantenimiento](#11-git-y-mantenimiento)
- [12. Solución de problemas](#12-solución-de-problemas)
- [13. Seguridad](#13-seguridad)

---

## 1. Aplicaciones publicadas

Los enlaces siguientes corresponden a los dominios compartidos para los despliegues del proyecto.

### Computer Vision

| Componente | Enlace | Uso |
|---|---|---|
| **Frontend (Vercel)** | [https://t3api-frontend.vercel.app/](https://t3api-frontend.vercel.app/) | Interfaz web para activar la cámara y visualizar la detección facial. |
| **Backend (Render)** | [https://t3api.onrender.com/](https://t3api.onrender.com/) | Servidor Django, Channels, Daphne y OpenCV. |
| **WebSocket seguro** | `wss://t3api.onrender.com/ws/detect/` | Canal utilizado por el frontend para transmitir fotogramas y recibir resultados. |

### Regresión lineal

| Componente | Enlace | Uso |
|---|---|---|
| **Frontend principal (Railway)** | [https://frontend-production-afa1ed0f.up.railway.app/](https://frontend-production-afa1ed0f.up.railway.app/) | Interfaz Django para ingresar los metros cuadrados y consultar una estimación. |
| **Frontend alternativo (Railway)** | [https://frontend-production-0073ff06.up.railway.app/](https://frontend-production-0073ff06.up.railway.app/) | Segundo dominio público configurado para el servicio frontend. |
| **Backend FastAPI (Railway)** | [https://tapi3-production.up.railway.app/](https://tapi3-production.up.railway.app/) | API que carga el modelo y calcula la predicción. |
| **Estado de la API** | [https://tapi3-production.up.railway.app/health](https://tapi3-production.up.railway.app/health) | Endpoint de comprobación del servicio y del modelo cargado. |
| **Documentación interactiva** | [https://tapi3-production.up.railway.app/docs](https://tapi3-production.up.railway.app/docs) | Documentación Swagger/OpenAPI de FastAPI. |
| **Esquema OpenAPI** | [https://tapi3-production.up.railway.app/openapi.json](https://tapi3-production.up.railway.app/openapi.json) | Especificación de las rutas y modelos de datos de la API. |

El endpoint de predicción es `POST https://tapi3-production.up.railway.app/predecir`. Recibe un JSON con `metros_cuadrados` y devuelve `precio_estimado` y `moneda`.

> Los dominios son los que se facilitaron durante la configuración de los servicios. Si Railway o Vercel generan dominios nuevos, actualiza esta sección y las variables de entorno correspondientes.

---

## 2. Descripción del repositorio

El repositorio reúne tres áreas de trabajo:

| Módulo | Objetivo | Tecnologías principales |
|---|---|---|
| `data_load/` | Lectura de archivos CSV, consumo de una API y extracción de información de sitios web. | Jupyter Notebook, Python, pandas, Requests, Beautiful Soup y lxml. |
| `ml_models/linear_regression/` | Entrenar y servir un modelo de regresión lineal que estima el precio de una vivienda a partir de su superficie. | scikit-learn, NumPy, Joblib, FastAPI, Pydantic, Django y Requests. |
| `ml_models/computer_vision/` | Capturar imágenes desde el navegador y detectar rostros con un clasificador Haar Cascade. | OpenCV, NumPy, Django Channels, Daphne, WebSocket, HTML, CSS y JavaScript. |

---

## 3. Estructura de carpetas

```text
T3Api/
├── data_load/
│   ├── 2.load_csv.ipynb
│   ├── 3.load_api.ipynb
│   ├── 4.load_webscraping.ipynb
│   └── data/
│       ├── characters.csv
│       ├── dataset_ventas.csv
│       └── web_scraping_libros.csv
│
├── ml_models/
│   ├── linear_regression/
│   │   ├── backend/
│   │   │   ├── main.py
│   │   │   ├── train.py
│   │   │   ├── requirements.txt
│   │   │   └── model/
│   │   │       └── linear_model.joblib
│   │   └── frontend/
│   │       ├── Dockerfile
│   │       ├── requirements.txt
│   │       └── pagina/
│   │           ├── manage.py
│   │           └── mysite/
│   │               ├── settings.py
│   │               ├── urls.py
│   │               ├── views.py
│   │               └── wsgi.py
│   │
│   └── computer_vision/
│       ├── Dockerfile
│       ├── .dockerignore
│       ├── .gitignore
│       ├── requirements.txt
│       ├── haarcascade_frontalface_default.xml
│       ├── frontend/
│       │   ├── index.html
│       │   ├── styles.css
│       │   ├── app.js
│       │   └── config.js
│       └── webapp/
│           ├── manage.py
│           ├── config/
│           │   ├── settings.py
│           │   ├── urls.py
│           │   ├── asgi.py
│           │   └── wsgi.py
│           └── detector/
│               ├── camera.py
│               ├── consumers.py
│               ├── face_detector.py
│               ├── routing.py
│               ├── urls.py
│               ├── views.py
│               ├── templates/
│               └── static/
│
└── README.md
```

---

## 4. Módulo Data Load

El módulo `data_load` contiene notebooks para practicar distintas formas de obtener, importar y preparar información.

| Archivo | Descripción |
|---|---|
| `2.load_csv.ipynb` | Importación de archivos CSV con pandas, inspección de DataFrames y revisión/limpieza básica de datos. |
| `3.load_api.ipynb` | Consumo de la [API de Rick and Morty](https://rickandmortyapi.com/api), lectura de respuestas JSON y manejo de datos con pandas. |
| `4.load_webscraping.ipynb` | Extracción de información de [Books to Scrape](https://books.toscrape.com/) mediante peticiones HTTP y análisis del HTML. |

### Herramientas utilizadas

- **Jupyter Notebook:** ejecución interactiva y documentación de los ejercicios.
- **pandas:** lectura, transformación, inspección y limpieza de datos tabulares.
- **Requests:** envío de solicitudes HTTP a servicios web y páginas.
- **JSON:** lectura de respuestas estructuradas de la API.
- **Beautiful Soup 4 (`bs4`):** análisis y selección de elementos HTML durante el web scraping.
- **lxml:** parser HTML/XML utilizado con Beautiful Soup.
- **CSV:** formato de almacenamiento de los datasets generados o utilizados en los ejercicios.

### Datasets incluidos

- `characters.csv`: datos de personajes utilizados en la práctica de consumo de API.
- `dataset_ventas.csv`: conjunto de datos de ventas utilizado en la práctica de lectura y análisis CSV.
- `web_scraping_libros.csv`: información de libros obtenida en el ejercicio de scraping.

Para ejecutar estos notebooks se necesita Jupyter y las librerías que utiliza cada ejercicio. Ejemplo de instalación de las dependencias de datos:

```powershell
python -m pip install jupyter pandas requests beautifulsoup4 lxml
```

Desde la raíz del repositorio:

```powershell
jupyter notebook
```

---

## 5. Proyecto de regresión lineal

### Objetivo

Estimar el precio de una vivienda en pesos colombianos (COP) a partir de su superficie en metros cuadrados. El modelo de regresión lineal se entrena con `scikit-learn`, se serializa con Joblib y se carga desde el backend FastAPI.

### Arquitectura

```text
Usuario
  │
  ▼
Frontend Django (Railway)
  │  POST con metros_cuadrados
  ▼
API FastAPI (Railway)
  │
  ├── Valida los datos con Pydantic
  ├── Carga model/linear_model.joblib con Joblib
  └── Calcula la predicción con scikit-learn
  │
  ▼
Respuesta JSON: precio_estimado y moneda COP
  │
  ▼
Frontend Django presenta el resultado
```

### Backend FastAPI

Ubicación: `ml_models/linear_regression/backend/`.

Archivos principales:

- `train.py`: crea y entrena el modelo `LinearRegression` y lo guarda en `model/linear_model.joblib`.
- `main.py`: instancia FastAPI, carga el modelo serializado, valida la entrada con Pydantic y publica los endpoints.
- `model/linear_model.joblib`: archivo serializado del modelo entrenado.
- `requirements.txt`: dependencias del servicio.

#### Endpoints

| Método | Ruta | Función |
|---|---|---|
| `GET` | `/health` | Informa si la API está disponible y si el modelo se ha cargado. |
| `POST` | `/predecir` | Recibe la superficie y devuelve el precio estimado en COP. |
| `GET` | `/docs` | Abre la documentación Swagger de FastAPI. |

Ejemplo de petición:

```json
{
  "metros_cuadrados": 100
}
```

Ejemplo de respuesta:

```json
{
  "metros_cuadrados": 100.0,
  "precio_estimado": 1408555555.56,
  "moneda": "COP"
}
```

La cifra anterior es un ejemplo de respuesta observada durante la comprobación del servicio; el valor depende del modelo desplegado.

#### Dependencias del backend

Declaradas en `ml_models/linear_regression/backend/requirements.txt`:

- **FastAPI:** framework para construir la API.
- **Uvicorn:** servidor ASGI utilizado para ejecutar FastAPI.
- **scikit-learn:** entrenamiento y predicción con `LinearRegression`.
- **Joblib:** serialización y carga del modelo.
- **Pydantic:** validación del cuerpo de la petición.
- **NumPy:** construcción de los datos numéricos enviados al modelo.
- **Matplotlib:** herramienta de visualización utilizada en el script de entrenamiento.

### Frontend Django

Ubicación: `ml_models/linear_regression/frontend/`.

El frontend recibe el valor de metros cuadrados, valida que sea un número positivo, envía una petición HTTP POST a FastAPI y presenta el precio estimado.

Dependencias declaradas en `frontend/requirements.txt`:

- **Django 6.1.3:** framework para la aplicación web.
- **Requests:** comunicación HTTP desde Django hacia FastAPI.
- **Gunicorn:** servidor WSGI utilizado en el despliegue del frontend.

### Ejecución local

Abre dos terminales desde la raíz del repositorio.

**Terminal 1 — API FastAPI:**

```powershell
cd .\ml_models\linear_regression\backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

La API local estará disponible en `http://127.0.0.1:8000`; su documentación se encontrará en `http://127.0.0.1:8000/docs`.

**Terminal 2 — Frontend Django:**

```powershell
cd .\ml_models\linear_regression\frontend
python -m pip install -r requirements.txt
cd .\pagina
python manage.py runserver 127.0.0.1:8001
```

Abre `http://127.0.0.1:8001` en el navegador. En desarrollo local, si no se establece `API_URL`, `views.py` utiliza por defecto `http://127.0.0.1:8000/predecir`.

---

## 6. Proyecto Computer Vision

### Objetivo

Detectar rostros en tiempo real utilizando la cámara del navegador. El frontend obtiene los fotogramas mediante la API `getUserMedia`, los transmite al backend por WebSocket y recibe el número de rostros y la imagen procesada con los rectángulos de detección.

### Componentes

- **Frontend estático:** `ml_models/computer_vision/frontend/` contiene `index.html`, `styles.css`, `app.js` y `config.js`.
- **Backend Django:** `ml_models/computer_vision/webapp/` contiene el proyecto Django y la aplicación `detector`.
- **Django Channels:** gestiona la conexión WebSocket.
- **Daphne:** ejecuta la aplicación ASGI.
- **OpenCV:** decodifica imágenes JPEG, convierte los fotogramas a escala de grises, ejecuta la detección y codifica el resultado.
- **Haar Cascade:** clasificador `haarcascade_frontalface_default.xml` para detección de rostros frontales.
- **NumPy:** convierte los bytes recibidos en arreglos que OpenCV puede procesar.

### Flujo de detección

1. El usuario autoriza el acceso a la cámara desde el navegador.
2. `app.js` captura fotogramas y los codifica como JPEG.
3. El navegador envía el contenido binario por `ws://` en local o `wss://` en producción.
4. `FaceDetectionConsumer` recibe el fotograma a través de Django Channels.
5. `FaceDetector` decodifica la imagen y aplica `CascadeClassifier.detectMultiScale()`.
6. OpenCV dibuja rectángulos alrededor de los rostros identificados.
7. El backend envía un mensaje JSON con el conteo de rostros y luego el JPEG procesado.
8. El frontend actualiza el contador y muestra la imagen devuelta.

### Dependencias de Computer Vision

Declaradas en `ml_models/computer_vision/requirements.txt`:

| Dependencia | Versión declarada | Función |
|---|---:|---|
| Django | `6.1.3` | Proyecto web y configuración HTTP. |
| Channels | `4.3.2` | Comunicación WebSocket y soporte ASGI. |
| Daphne | `4.2.3` | Servidor ASGI. |
| NumPy | `>=2.0,<3.0` | Manejo de arreglos de imagen. |
| opencv-contrib-python-headless | `5.1.0.95` | Procesamiento de imágenes y módulos OpenCV necesarios para el clasificador. |

Se utiliza la distribución *headless* porque el contenedor de producción no necesita abrir ventanas gráficas. No deben instalarse simultáneamente distintas distribuciones de OpenCV en el mismo entorno virtual.

### Ejecución local

Se recomienda Python 3.12 para coincidir con la versión usada por el contenedor Docker de producción.

Instala las dependencias desde la raíz del repositorio:

```powershell
python -m pip install -r .\ml_models\computer_vision\requirements.txt
```

**Terminal 1 — Backend Daphne:**

```powershell
cd .\ml_models\computer_vision\webapp
python -m daphne -b 127.0.0.1 -p 8000 config.asgi:application
```

**Terminal 2 — Frontend estático:**

```powershell
cd .\ml_models\computer_vision\frontend
python -m http.server 5500
```

Abre `http://127.0.0.1:5500/`, concede el permiso de cámara y pulsa **Iniciar escaneo**.

`frontend/config.js` configura automáticamente el WebSocket local (`ws://127.0.0.1:8000/ws/detect/`) o el WebSocket de producción (`wss://t3api.onrender.com/ws/detect/`).

---

## 7. Herramientas y tecnologías

### Lenguajes y formatos

| Herramienta | Uso en el proyecto |
|---|---|
| **Python 3.12** | Notebooks, entrenamiento de modelos, APIs y procesamiento de imágenes. |
| **HTML5** | Estructura de las interfaces web. |
| **CSS3** | Estilos de las interfaces. |
| **JavaScript** | Cámara del navegador, envío de fotogramas y comunicación WebSocket. |
| **JSON** | Intercambio de datos entre frontend y API, y formato de notebooks. |
| **CSV** | Almacenamiento tabular de los ejercicios de carga de datos. |
| **XML** | Archivo de configuración del clasificador Haar Cascade. |

### Frameworks y librerías

| Herramienta | Uso |
|---|---|
| **Jupyter Notebook** | Desarrollo y documentación interactiva de los ejercicios de datos. |
| **pandas** | Lectura y transformación de datasets. |
| **Requests** | Peticiones HTTP a APIs y comunicación entre Django y FastAPI. |
| **Beautiful Soup 4** | Extracción de elementos de páginas HTML. |
| **lxml** | Parser HTML/XML usado en web scraping. |
| **FastAPI** | API de predicción de regresión lineal. |
| **Uvicorn** | Servidor ASGI para FastAPI. |
| **Django** | Frontend web de regresión lineal y backend web de Computer Vision. |
| **Gunicorn** | Servidor de producción para el frontend Django de regresión lineal. |
| **scikit-learn** | Entrenamiento del modelo de regresión lineal. |
| **Joblib** | Guardado y carga del modelo entrenado. |
| **Pydantic** | Validación de datos de entrada de FastAPI. |
| **NumPy** | Operaciones numéricas y manipulación de arreglos. |
| **Matplotlib** | Visualización de datos y de la regresión durante el entrenamiento. |
| **OpenCV** | Procesamiento de imágenes y detección facial. |
| **Django Channels** | Manejo de conexiones WebSocket. |
| **Daphne** | Servidor ASGI para Django Channels. |
| **WebSocket** | Comunicación bidireccional entre el navegador y Computer Vision. |

### Desarrollo, contenedores y despliegue

| Herramienta | Uso |
|---|---|
| **Visual Studio Code** | Editor de código del proyecto. |
| **PowerShell** | Terminal utilizada para comandos, entornos virtuales y Git en Windows. |
| **Node.js** | Comprobación de sintaxis de JavaScript con `node --check`. No es necesario para servir el frontend estático. |
| **venv** | Aislamiento de dependencias Python durante desarrollo local. |
| **Docker** | Construcción de la imagen del backend Computer Vision y contenedor del frontend Django de regresión lineal. |
| **Git** | Control de versiones. |
| **GitHub** | Repositorio remoto y origen de los despliegues. |
| **Railway** | Despliegue del frontend Django y la API FastAPI de regresión lineal. |
| **Render** | Despliegue del backend de Computer Vision mediante Docker. |
| **Vercel** | Despliegue del frontend estático de Computer Vision. |

---

## 8. Ejecución local

### Requisitos generales

- Git.
- Python 3.12 recomendado.
- Visual Studio Code u otro editor.
- PowerShell en Windows o una terminal equivalente.
- Navegador con permisos de cámara para probar Computer Vision.

### Clonar el proyecto

```powershell
git clone https://github.com/sebas17-code/T3Api.git
cd T3Api
```

### Crear entorno virtual (opcional, recomendado)

Desde la raíz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instala por separado las dependencias del módulo que vayas a ejecutar; cada carpeta mantiene su propio `requirements.txt`.

- [Data Load](#4-módulo-data-load)
- [Regresión lineal](#5-proyecto-de-regresión-lineal)
- [Computer Vision](#6-proyecto-computer-vision)

---

## 9. Variables de entorno para producción

Las variables deben configurarse en el panel de cada servicio. No guardes claves reales en `.env`, notebooks, código ni commits.

### Regresión lineal — servicio Frontend (Railway)

| Variable | Valor o propósito |
|---|---|
| `DJANGO_SECRET_KEY` | Clave privada de Django. Obligatoria para iniciar el frontend. |
| `DJANGO_DEBUG` | `False` en producción. |
| `DJANGO_ALLOWED_HOSTS` | Hosts permitidos, separados por coma. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Orígenes HTTPS confiables, separados por coma. |
| `API_URL` | `https://tapi3-production.up.railway.app/predecir`. Dirección del endpoint de predicción FastAPI. |

Valores de ejemplo para los dominios públicos actuales:

```text
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=frontend-production-afa1ed0f.up.railway.app,frontend-production-0073ff06.up.railway.app
DJANGO_CSRF_TRUSTED_ORIGINS=https://frontend-production-afa1ed0f.up.railway.app,https://frontend-production-0073ff06.up.railway.app
API_URL=https://tapi3-production.up.railway.app/predecir
DJANGO_SECRET_KEY=<configurar una clave privada>
```

`DJANGO_SECRET_KEY` debe contener una clave generada para el servicio; no copies el texto de ejemplo literalmente.

### Computer Vision — servicio Backend (Render)

| Variable | Valor o propósito |
|---|---|
| `DJANGO_DEBUG` | `False` en producción. |
| `DJANGO_SECRET_KEY` | Clave privada de Django. |
| `FRONTEND_URL` | `https://t3api-frontend.vercel.app` para autorizar el origen del frontend mediante `OriginValidator`. |
| `RENDER_EXTERNAL_HOSTNAME` | Hostname asignado por Render; la plataforma lo proporciona. |
| `PORT` | Puerto proporcionado automáticamente por Render. |

Ejemplo:

```text
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=<configurar una clave privada>
FRONTEND_URL=https://t3api-frontend.vercel.app
```

Para generar una clave Django desde PowerShell:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Genera una clave distinta para cada aplicación Django y guárdala únicamente en las variables privadas del proveedor de despliegue.

### Frontend Computer Vision (Vercel)

El frontend estático obtiene la dirección del WebSocket mediante `frontend/config.js`, por lo que no requiere variables de entorno para esa dirección en la configuración actual.

---

## 10. Despliegue

### A. Computer Vision

**Backend en Render**

| Campo | Configuración |
|---|---|
| Repositorio | `sebas17-code/T3Api` |
| Rama | `main` |
| Runtime | Docker |
| Root Directory | `ml_models/computer_vision` |
| Dockerfile | `Dockerfile` |
| Contexto | `.` |

El Dockerfile usa `python:3.12-slim`, instala las dependencias de `requirements.txt`, copia el clasificador Haar Cascade y el directorio `webapp`, y ejecuta Daphne en `0.0.0.0` usando el puerto definido por Render.

**Frontend en Vercel**

| Campo | Configuración |
|---|---|
| Repositorio | `sebas17-code/T3Api` |
| Rama | `main` |
| Framework Preset | `Other` |
| Root Directory | `ml_models/computer_vision/frontend` |
| Build Command | Vacío (sitio estático). |
| Output Directory | `.` |
| Install Command | Vacío. |

### B. Regresión lineal

**Frontend Django en Railway**

- Servicio desplegado desde `ml_models/linear_regression/frontend`.
- El despliegue utiliza el Dockerfile de esa carpeta.
- Gunicorn debe escuchar en `0.0.0.0:$PORT`.
- El puerto de destino configurado para los dominios públicos compartidos es `8080`.
- Debe disponer de `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS` y `API_URL` como variables de entorno.

**Backend FastAPI en Railway**

- Código ubicado en `ml_models/linear_regression/backend`.
- Servicio público en `https://tapi3-production.up.railway.app`.
- Debe mantener disponible el archivo `model/linear_model.joblib` que carga `main.py`.
- Expone `/health` y `/predecir`.

**Comunicación entre los servicios**

El frontend Django no debe apuntar a `127.0.0.1` cuando está desplegado: esa dirección representa el propio contenedor del frontend. En Railway se debe configurar:

```text
API_URL=https://tapi3-production.up.railway.app/predecir
```

En local, si no se define `API_URL`, el frontend usa el backend local `http://127.0.0.1:8000/predecir`.

---

## 11. Git y mantenimiento

El proyecto utiliza la rama principal `main`. Flujo básico recomendado:

```powershell
git status
git add <archivos-o-carpetas>
git commit -m "Descripción del cambio"
git push origin main
```

Antes de hacer un commit:

1. Revisa los archivos modificados con `git status`.
2. Comprueba que no se incluyan claves, archivos `.env`, bases de datos locales, cachés ni copias de respaldo.
3. Usa `git diff --cached --check` para detectar espacios al final de línea y otros problemas de formato.
4. Verifica que los cambios correspondan al módulo que deseas publicar.

Los archivos `.gitignore` y `.dockerignore` contienen exclusiones para evitar versionar archivos temporales o incluir elementos innecesarios en la imagen Docker.

---

## 12. Solución de problemas

### Regresión lineal: el frontend muestra “Error al comunicarse con la API”

1. Abre [el estado de FastAPI](https://tapi3-production.up.railway.app/health) y verifica que `modelo_cargado` sea `true`.
2. Comprueba que [la documentación de FastAPI](https://tapi3-production.up.railway.app/docs) esté disponible y que exista `POST /predecir`.
3. En las variables del servicio **Frontend Django** de Railway, verifica `API_URL=https://tapi3-production.up.railway.app/predecir`.
4. No configures `API_URL` en el backend FastAPI: debe estar en el servicio que ejecuta Django y realiza la petición `requests.post()`.
5. Revisa los logs del frontend. Si aparece `127.0.0.1:8000`, Django no recibió la variable `API_URL` y está usando el valor de respaldo local.

### Regresión lineal: Django muestra HTTP 400

Comprueba que `DJANGO_ALLOWED_HOSTS` contenga los dominios Railway sin `https://` y que `DJANGO_CSRF_TRUSTED_ORIGINS` contenga los orígenes completos con `https://`. Después aplica las variables y reinicia o despliega de nuevo el servicio.

### Regresión lineal: Django no inicia y solicita `DJANGO_SECRET_KEY`

Agrega `DJANGO_SECRET_KEY` como variable privada en el servicio Frontend de Railway. No la escribas directamente en `settings.py` ni la publiques en GitHub.

### Computer Vision: no se puede conectar al WebSocket

1. Verifica que el backend Render esté en estado **Live**.
2. Comprueba el dominio de Render y la ruta `/ws/detect/`.
3. En el servicio Render revisa que `FRONTEND_URL` coincida exactamente con `https://t3api-frontend.vercel.app`.
4. Confirma que el frontend utilice `wss://t3api.onrender.com/ws/detect/` en producción.
5. Consulta la consola del navegador y los logs de Render.

### Computer Vision: `cv2` no tiene `CascadeClassifier`

Verifica que esté instalada la dependencia `opencv-contrib-python-headless==5.1.0.95` según `ml_models/computer_vision/requirements.txt`. Evita instalar al mismo tiempo otras distribuciones de OpenCV en el mismo entorno.

### Computer Vision: no se encuentra Haar Cascade

Comprueba que `haarcascade_frontalface_default.xml` exista en `ml_models/computer_vision/` y que el Dockerfile lo copie al contenedor. Revisa la ruta de `CASCADE_PATH` en `webapp/detector/face_detector.py`.

### Computer Vision: la cámara no funciona

- Concede permiso para usar la cámara en el navegador.
- Selecciona la cámara correcta si hay varios dispositivos.
- Utiliza `localhost` o `127.0.0.1` en pruebas locales y HTTPS en producción.
- Cierra otras aplicaciones que estén utilizando la cámara.

### Computer Vision: la detección presenta retraso

Cada fotograma viaja desde el navegador hasta Render, se procesa con OpenCV y vuelve al navegador. La latencia depende de la conexión de red, del tamaño de los fotogramas y de los recursos disponibles en el servidor. El frontend limita los fotogramas pendientes para evitar acumular una cola de procesamiento.

---

## 13. Seguridad

- No publiques `DJANGO_SECRET_KEY`, tokens, contraseñas ni archivos `.env`.
- Mantén `DJANGO_DEBUG=False` en los servicios de producción.
- Configura `ALLOWED_HOSTS` y `CSRF_TRUSTED_ORIGINS` solo con los dominios que correspondan a la aplicación.
- Restringe `FRONTEND_URL` al dominio autorizado de Vercel.
- Usa HTTPS para las interfaces públicas y WSS para la comunicación WebSocket en producción.
- No agregues entornos virtuales, cachés, archivos `.pyc`, bases SQLite locales ni respaldos al repositorio.
- No instales varias distribuciones de OpenCV simultáneamente en un mismo entorno Python.

---

## Enlaces principales

- **Repositorio GitHub:** [https://github.com/sebas17-code/T3Api](https://github.com/sebas17-code/T3Api)
- **Computer Vision — Frontend Vercel:** [https://t3api-frontend.vercel.app/](https://t3api-frontend.vercel.app/)
- **Computer Vision — Backend Render:** [https://t3api.onrender.com/](https://t3api.onrender.com/)
- **Computer Vision — WebSocket:** `wss://t3api.onrender.com/ws/detect/`
- **Regresión lineal — Frontend Railway (principal):** [https://frontend-production-afa1ed0f.up.railway.app/](https://frontend-production-afa1ed0f.up.railway.app/)
- **Regresión lineal — Frontend Railway (alternativo):** [https://frontend-production-0073ff06.up.railway.app/](https://frontend-production-0073ff06.up.railway.app/)
- **Regresión lineal — API Railway:** [https://tapi3-production.up.railway.app/](https://tapi3-production.up.railway.app/)
- **Regresión lineal — Health:** [https://tapi3-production.up.railway.app/health](https://tapi3-production.up.railway.app/health)
- **Regresión lineal — Swagger:** [https://tapi3-production.up.railway.app/docs](https://tapi3-production.up.railway.app/docs)

---

**Proyecto:** T3ML  
**Repositorio:** `sebas17-code/T3Api`  
**Rama principal:** `main`
