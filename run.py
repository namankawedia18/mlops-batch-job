from utils.config import load_config


def main():
    try:
        config = load_config("config.yaml")

        print("Configuration Loaded Successfully!")
        print(config)

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()