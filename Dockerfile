FROM python:3.15.0rc1-slim-bookworm

WORKDIR /app

COPY requirements.lock .
RUN pip install --no-cache-dir --require-hashes -r requirements.lock

COPY src/ ./src/

RUN useradd --create-home --shell /usr/sbin/nologin appuser
USER appuser

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
