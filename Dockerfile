FROM python:3.12.10
WORKDIR /app
COPY requirements.txt .
RUN  pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "wsgi:app"]


Commission Tracker API - Supabase
Supabase password  5nyzJ4c4TpESwmRd