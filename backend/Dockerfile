FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir gunicorn==25.3.0
COPY manage.py .
COPY api/ api/
COPY backend/ backend/
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "backend.wsgi:application"]
