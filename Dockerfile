FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY client.py .
COPY tests/ ./tests/

COPY .env .

CMD ["pytest", "tests/", "--maxfail=1", "--disable-warnings", "-q"]

