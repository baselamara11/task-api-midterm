# Official, slim Python base image (3.11+ required by the course).
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# 1) Dependencies first: this layer stays cached until requirements.txt changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2) Application code last: a code change only rebuilds from here down.
COPY app/ ./app/

# The SQLite default (no DATABASE_URL) needs ./data to exist; run as a non-root user.
RUN useradd --create-home --uid 10001 appuser \
    && mkdir -p /app/data \
    && chown appuser:appuser /app/data
USER appuser

EXPOSE 8000

# Listen on 0.0.0.0 so the port published with -p 8000:8000 is reachable from the host.
CMD ["uvicorn", "app.mainx:app", "--host", "0.0.0.0", "--port", "8000"]
