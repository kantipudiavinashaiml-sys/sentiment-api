FROM python:3.9-slim
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt
COPY sentiment_api_combined.py /app/sentiment_api_combined.py
EXPOSE 8000
CMD ["uvicorn", "sentiment_api_combined:app", "--host", "0.0.0.0", "--port", "8000"]
