FROM python:3.14-slim

WORKDIR /app

COPY Requirements.txt .
RUN pip install --no-cache-dir -r Requirements.txt

COPY . .

CMD gunicorn --bind 0.0.0.0:${PORT:-8000} app:app
