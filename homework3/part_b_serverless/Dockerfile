FROM python:3.11-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    ORT_THREADS=1 \
    PORT=8080

COPY part_b_serverless/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY model/ ./model/
COPY part_b_serverless/handler.py ./handler.py

EXPOSE 8080
CMD ["sh", "-c", "uvicorn handler:app --host 0.0.0.0 --port ${PORT:-8080}"]
