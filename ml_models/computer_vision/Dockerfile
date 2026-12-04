
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV AUTOBAHN_USE_NVX=0

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libglib2.0-0 \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt

COPY haarcascade_frontalface_default.xml ./haarcascade_frontalface_default.xml

COPY webapp ./webapp

WORKDIR /app/webapp

CMD ["sh", "-c", "python -m daphne -b 0.0.0.0 -p ${PORT:-10000} config.asgi:application"]
