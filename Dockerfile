FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

# Installer git (si besoin pour certains packages)
RUN apt-get update && apt-get install -y git curl build-essential libpq-dev \
    && pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]