FROM python:3.12.10
WORKDIR /app
COPY requirements.txt .
RUN  pip install -r requirements.txt
COPY . .
CMD ["sh", "-c", "flask db upgrade && gunicorn --bind 0.0.0.0:$PORT:-8000 wsgi:app"]

