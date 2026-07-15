from utils.config import load_config
from utils.data_loader import load_dataset
from utils.validator import validate_dataset
from utils.processor import (
    calculate_rolling_mean,
    generate_signal
)


def main():

    try:

        config = load_config("config.yaml")

        print("✓ Configuration Loaded")

        df = load_dataset("data/data.csv")

        validate_dataset(df)

        print("✓ Dataset Loaded")

        df = calculate_rolling_mean(
            df,
            config["window"]
        )

        df = generate_signal(df)

        print(df.head(10))

    except Exception as e:

        print(f"Error: {e}")


if __name__ == "__main__":
    main()