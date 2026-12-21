# syntax=docker/dockerfile:1
FROM python:3.12-slim

WORKDIR /app
COPY app.py index.html /app/

ENV PORT=8088
EXPOSE 8088

CMD ["python", "app.py"]
