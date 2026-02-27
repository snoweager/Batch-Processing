# 🐍 Batch Processing Task

An MLOps project production-style, deterministic batch pipeline that computes a rolling mean–based trading signal and outputs strict JSON metrics with professional logging and Docker support.

---

# 1️⃣ Project Overview

This project implements a minimal MLOps batch job that:

- Validates configuration and dataset inputs
- Computes a rolling mean on the `close` column
- Generates a binary trading signal
- Produces deterministic metrics
- Logs execution steps professionally
- Outputs strict-format JSON
- Runs reproducibly via Docker

The system is designed to mimic real-world batch ML workflows with proper observability and error handling.

---

# 2️⃣ Architecture

```

mlops-task/
│
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── README.md
├── metrics.json
├── run.log
├── report.docx
└── presentation.pptx

```

### Execution Flow

1. CLI parsing (argparse)
2. Logging initialization
3. Config validation
4. Determinism setup (`np.random.seed`)
5. Dataset validation
6. Rolling mean computation
7. Signal generation
8. Metrics computation
9. JSON output
10. Proper exit code handling

---

# 3️⃣ Determinism Strategy

To ensure reproducibility:

- `seed` is required in `config.yaml`
- `np.random.seed(seed)` is set at runtime
- Rolling mean logic is deterministic
- No hidden randomness

Same input + same config = same output.

---

# 4️⃣ Observability

Professional logging using Python's `logging` module.

### Format:
```

%(asctime)s - %(levelname)s - %(message)s

```

### Logged Events:
- Job start
- Config loaded
- Dataset loaded
- Rolling mean computed
- Signal generated
- Metrics summary
- Job completion
- Exceptions (ERROR level)

Logs are written to `run.log`.

---

# 5️⃣ Local Run

## Install dependencies

```

pip install -r requirements.txt

```

## Run the job

```

python run.py 
--input data.csv 
--config config.yaml 
--output metrics.json 
--log-file run.log

```

### Expected:
- `metrics.json` created
- `run.log` created
- JSON printed to console
- Exit code 0 on success

---

# 6️⃣ Docker Run

## Build

```

docker build -t mlops-task .

```

## Run

```

docker run --rm mlops-task

````

### Expected:
- JSON printed to console
- Exit code 0 (success)
- Exit code 1 (failure case)
- `metrics.json` and `run.log` generated inside container

---

# 7️⃣ Example Output JSON

## ✅ Success

```json
{
  "version": "v1",
  "rows_processed": 9981,
  "metric": "signal_rate",
  "value": 0.4991,
  "latency_ms": 22,
  "seed": 42,
  "status": "success"
}
````

## ❌ Error

```json
{
  "version": "v1",
  "status": "error",
  "error_message": "Missing required column: close"
}
```

Strict JSON contract enforced.
No additional keys are allowed.

---

# 8️⃣ Error Handling Strategy

The pipeline gracefully handles:

| Scenario               | Behavior             |
| ---------------------- | -------------------- |
| Config file missing    | Error JSON + exit(1) |
| Missing config keys    | Error JSON + exit(1) |
| Input CSV missing      | Error JSON + exit(1) |
| Invalid CSV format     | Error JSON + exit(1) |
| Empty dataset          | Error JSON + exit(1) |
| Missing `close` column | Error JSON + exit(1) |

Important guarantees:

* `metrics.json` is always written
* JSON is always printed to stdout
* Exit code is 1 for failures
* Logging captures the exception

---

# ✅ Checklist Completed

* [x] Clean repository structure
* [x] Config-driven execution
* [x] Deterministic behavior
* [x] Strict JSON output contract
* [x] Professional logging
* [x] Robust error handling
* [x] Proper exit codes
* [x] Dockerized execution
* [x] Reproducible local + container runs

---

# 🏁 Conclusion

This project demonstrates:

* Production-grade script structure
* Defensive input validation
* Deterministic computation
* Observability best practices
* Containerized reproducibility

Designed to reflect real-world MLOps batch processing standards.

```