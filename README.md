# 🚀 MLOps Batch Job

A minimal MLOps-style batch processing pipeline built in Python. This project demonstrates configuration management, data validation, logging, metrics generation, and Dockerization, following production-style engineering practices.

---

## 📌 Features

- Load configuration from a YAML file
- Read and validate CSV datasets
- Compute rolling mean on the `close` column
- Generate binary trading signals
- Generate structured metrics in JSON format
- Maintain detailed execution logs
- Command Line Interface (CLI) using `argparse`
- Dockerized for reproducible execution

---

## 🏗️ Project Structure

```text
mlops-batch-job/
│
├── data/
│   └── data.csv
│
├── output/
│   ├── metrics.json
│   └── run.log
│
├── utils/
│   ├── cli.py
│   ├── config.py
│   ├── data_loader.py
│   ├── validator.py
│   ├── processor.py
│   ├── metrics.py
│   └── logger.py
│
├── run.py
├── config.yaml
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/mlops-batch-job.git
cd mlops-batch-job
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

**Windows**

```bash
.\.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

```bash
python run.py \
--input data/data.csv \
--config config.yaml \
--output output/metrics.json \
--log-file output/run.log
```

### PowerShell

```powershell
python run.py --input data/data.csv --config config.yaml --output output/metrics.json --log-file output/run.log
```

---

## 🐳 Docker

### Build Image

```bash
docker build -t mlops-batch-job .
```

### Run Container

```bash
docker run --rm mlops-batch-job
```

---

## 📊 Processing Pipeline

```
Load Configuration
        │
        ▼
Validate Configuration
        │
        ▼
Load Dataset
        │
        ▼
Validate Dataset
        │
        ▼
Calculate Rolling Mean
        │
        ▼
Generate Trading Signals
        │
        ▼
Generate Metrics
        │
        ▼
Write Logs
```

---

## 📈 Metrics Output

Example:

```json
{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.5032,
    "latency_ms": 45.17,
    "seed": 42,
    "status": "success"
}
```

---

## 📝 Log Output

Example:

```
2026-07-15 21:12:30 | INFO | Starting pipeline
2026-07-15 21:12:30 | INFO | Configuration loaded
2026-07-15 21:12:30 | INFO | Dataset loaded
2026-07-15 21:12:30 | INFO | Rolling mean calculated
2026-07-15 21:12:30 | INFO | Signals generated
2026-07-15 21:12:30 | INFO | Metrics generated
2026-07-15 21:12:30 | INFO | Pipeline completed successfully
```

---

## 🛠️ Technologies Used

- Python 3.11
- Pandas
- NumPy
- PyYAML
- Docker
- JSON
- Logging
- argparse

---

## 🎯 Learning Outcomes

This project demonstrates:

- Configuration management
- Data validation
- Data preprocessing
- Rolling window calculations
- Structured logging
- Metrics generation
- CLI development
- Dockerization
- Production-style project organization

---

## 📄 License

This project is licensed under the MIT License.