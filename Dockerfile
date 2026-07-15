FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p output

CMD ["python", "run.py", "--input", "data/data.csv", "--config", "config.yaml", "--output", "output/metrics.json", "--log-file", "output/run.log"]