FROM python:3.11-slim

WORKDIR /app

# Install system dependencies (curl for healthcheck, sqlite for DB)
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

# Create data directory for SQLite
RUN mkdir -p /data

# Install Python dependencies
COPY pyproject.toml ./
RUN pip install --no-cache-dir hatchling && pip install --no-cache-dir .

# Copy application
COPY app ./app

# Environment
ENV DEVCLI_HOST=0.0.0.0
ENV DEVCLI_PORT=8000
ENV DEVCLI_DATABASE_URL=sqlite:////data/devcli.db

EXPOSE 8000

# Healthcheck
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
    CMD curl -f http://localhost:8000/ || exit 1

# Run
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
