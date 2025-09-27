FROM python:3.11-slim
RUN pip install --no-cache-dir httpx==0.27.2
WORKDIR /app
COPY main.py .
CMD ["python","/app/main.py"]
