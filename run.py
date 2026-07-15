import time

from utils.config import load_config
from utils.cli import parse_arguments
from utils.data_loader import load_dataset
from utils.validator import validate_dataset
from utils.processor import calculate_rolling_mean, generate_signal
from utils.logger import setup_logger
from utils.metrics import (
    write_success_metrics,
    write_error_metrics
)


def main():
    start_time = time.perf_counter()

    args = parse_arguments()

    logger = setup_logger(args.log_file)

    try:
        # ----------------------------
        # Load Configuration
        # ----------------------------
        logger.info("Starting pipeline...")

        config = load_config(args.config)

        logger.info(
            f"Configuration loaded | "
            f"seed={config['seed']} | "
            f"window={config['window']} | "
            f"version={config['version']}"
        )

        # ----------------------------
        # Load Dataset
        # ----------------------------
        df = load_dataset(args.input)

        logger.info(f"Dataset loaded successfully. Rows: {len(df)}")

        validate_dataset(df)

        logger.info("Dataset validation passed.")

        # ----------------------------
        # Processing
        # ----------------------------
        df = calculate_rolling_mean(df, config["window"])

        logger.info("Rolling mean calculated.")

        df = generate_signal(df)

        logger.info("Signals generated.")

        # ----------------------------
        # Metrics
        # ----------------------------
        latency_ms = (time.perf_counter() - start_time) * 1000

        signal_rate = df["signal"].mean()

        metrics = write_success_metrics(
            output_path=args.output,
            version=config["version"],
            rows_processed=len(df),
            signal_rate=signal_rate,
            latency_ms=latency_ms,
            seed=config["seed"]
        )

        logger.info(f"Metrics generated: {metrics}")

        logger.info("Pipeline completed successfully.")

        print("\n===== Pipeline Summary =====")
        print(df.head())
        print("\nMetrics:")
        print(metrics)

    except Exception as e:

        logger.error(str(e))

        write_error_metrics(
            output_path=args.output,
            version="unknown",
            error_message=str(e)
        )

        print(f"\nError: {e}")


if __name__ == "__main__":
    main()