FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir "Flask>=3,<4"

ENV FLASK_APP=app.py

EXPOSE 5000