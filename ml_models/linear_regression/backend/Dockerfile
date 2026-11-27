<<<<<<< HEAD
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
=======
FROM python:3.10-slim

WORKDIR /backend

COPY requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Entrena y genera el artefacto en build
RUN python train.py

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
>>>>>>> f567d80 (feat: configuracion de dockerfile)
