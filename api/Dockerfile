FROM python:3.11-slim

# Evitar archivos .pyc y habilitar salida sin buffer en logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código fuente y pruebas
COPY src/ ./src/
COPY tests/ ./tests/

# Exponer puerto interno 5000 (no publicado directamente al host)
EXPOSE 5000

# Ejecutar la API
CMD ["python", "src/app.py"]