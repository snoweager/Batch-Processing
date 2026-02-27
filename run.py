import argparse
import yaml
import numpy as np
import pandas as pd
import time
import json
import os
import logging
import sys


# -----------------------------
# CLI Parsing
# -----------------------------
def parse_args():
    parser = argparse.ArgumentParser(description="Minimal MLOps Batch Job")

    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--config", required=True, help="Path to config YAML file")
    parser.add_argument("--output", required=True, help="Path to output metrics JSON")
    parser.add_argument("--log-file", required=True, help="Path to log file")

    return parser.parse_args()


# -----------------------------
# Logging Setup
# -----------------------------
def setup_logging(log_path):
    logging.basicConfig(
        filename=log_path,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


# -----------------------------
# Metrics Writer
# -----------------------------
def write_metrics(output_path, metrics_dict):
    with open(output_path, "w") as f:
        json.dump(metrics_dict, f, indent=2)


# -----------------------------
# Config Validation
# -----------------------------
def validate_config(config_path):
    if not os.path.exists(config_path):
        raise FileNotFoundError("Config file not found")

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    if not isinstance(config, dict):
        raise ValueError("Invalid config structure")

    required_keys = ["seed", "window", "version"]
    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing required config key: {key}")

    return config


# -----------------------------
# Dataset Validation
# -----------------------------
def validate_dataset(input_path):
    if not os.path.exists(input_path):
        raise FileNotFoundError("Input CSV file not found")

    try:
        df = pd.read_csv(input_path)
    except Exception:
        raise ValueError("Invalid CSV format")

    if df.empty:
        raise ValueError("Input CSV file is empty")

    df.columns = [col.strip().lower() for col in df.columns]

    if "close" not in df.columns:
        raise ValueError("Missing required column: close")

    return df


# -----------------------------
# Main Execution
# -----------------------------
def main():
    start_time = time.time()
    args = parse_args()

    setup_logging(args.log_file)
    logging.info("Job started")

    try:
        config = validate_config(args.config)
        logging.info("Config loaded successfully")

        seed = config["seed"]
        window = config["window"]

        np.random.seed(seed)

        df = validate_dataset(args.input)
        logging.info(f"Dataset loaded successfully with {len(df)} rows")

        # Rolling Mean
        df["rolling_mean"] = df["close"].rolling(window=window).mean()
        logging.info("Rolling mean computed")

        # Drop NaNs before signal
        df = df.dropna(subset=["rolling_mean"])

        # Signal
        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)
        logging.info("Signal generated")

        # Metrics
        rows_processed = len(df)
        signal_rate = round(df["signal"].mean(), 4)
        latency_ms = int((time.time() - start_time) * 1000)

        logging.info(
            f"Metrics summary | rows_processed={rows_processed}, "
            f"signal_rate={signal_rate}, latency_ms={latency_ms}"
        )

        result = {
            "version": "v1",
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": signal_rate,
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }

        logging.info("Job completed successfully")

        # ✅ SUCCESS OUTPUT
        write_metrics(args.output, result)
        print(json.dumps(result))
        sys.exit(0)

    except Exception as e:
        logging.error(f"Job failed: {str(e)}")

        result = {
            "version": "v1",
            "status": "error",
            "error_message": str(e)
        }

        # ✅ ERROR OUTPUT
        write_metrics(args.output, result)
        print(json.dumps(result))
        sys.exit(1)


if __name__ == "__main__":
    main()