from utils.config import load_config
from utils.data_loader import load_dataset
from utils.validator import validate_dataset


def main():
    try:
        config = load_config("config.yaml")

        print("Configuration Loaded Successfully!")

        df = load_dataset("data/data.csv")

        validate_dataset(df)

        print("Dataset Loaded Successfully!")
        print(f"Rows Loaded : {len(df)}")
        print(f"Columns : {list(df.columns)}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()