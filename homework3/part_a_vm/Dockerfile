FROM python:3.11-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    ORT_THREADS=2

COPY part_a_vm/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY model/ ./model/
COPY part_a_vm/app.py ./app.py

EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
