import json
import os


def write_success_metrics(
    output_path,
    version,
    rows_processed,
    signal_rate,
    latency_ms,
    seed
):
    """
    Write success metrics to a JSON file.
    """

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    metrics = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": round(latency_ms, 2),
        "seed": seed,
        "status": "success"
    }

    with open(output_path, "w") as f:
        json.dump(metrics, f, indent=4)

    return metrics

def write_error_metrics(
    output_path,
    version,
    error_message
):
    """
    Write error metrics.
    """

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    metrics = {
        "version": version,
        "status": "error",
        "error_message": error_message
    }

    with open(output_path, "w") as f:
        json.dump(metrics, f, indent=4)

    return metrics