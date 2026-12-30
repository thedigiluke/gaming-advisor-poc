FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY pyproject.toml README.md ./
COPY gaming_catalog ./gaming_catalog
COPY benchmark ./benchmark
RUN pip install --no-cache-dir .
EXPOSE 8000
CMD ["sh", "-c", "uvicorn gaming_catalog.api:app --host 0.0.0.0 --port ${PORT:-8000}"]
