
FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir gradio==6.32.0 openai

COPY app.py /app/app.py

EXPOSE 8080

CMD ["python", "-u", "/app/app.py"]
