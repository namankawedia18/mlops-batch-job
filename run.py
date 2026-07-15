from utils.config import load_config
from utils.data_loader import load_dataset
from utils.validator import validate_dataset
from utils.processor import calculate_rolling_mean, generate_signal
from utils.logger import setup_logger


def main():

    logger = setup_logger("output/run.log")
    print("Logger initialized")

    try:

        logger.info("Starting pipeline...")

        config = load_config("config.yaml")

        logger.info(
            f"Configuration loaded | "
            f"seed={config['seed']} | "
            f"window={config['window']} | "
            f"version={config['version']}"
        )

        df = load_dataset("data/data.csv")

        logger.info(f"Dataset loaded successfully. Rows: {len(df)}")

        validate_dataset(df)

        logger.info("Dataset validation passed.")

        df = calculate_rolling_mean(df, config["window"])

        logger.info("Rolling mean calculated.")

        df = generate_signal(df)

        logger.info("Signals generated.")

        print(df.head())

        logger.info("Pipeline completed successfully.")

    except Exception as e:

        logger.error(str(e))

        print(f"Error: {e}")

if __name__ == "__main__":
    main()