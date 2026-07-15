import yaml


REQUIRED_FIELDS = ["seed", "window", "version"]


def load_config(config_path):
    """
    Load and validate the YAML configuration file.
    """

    try:
        with open(config_path, "r") as file:
            config = yaml.safe_load(file)

        if config is None:
            raise ValueError("Config file is empty.")

        for field in REQUIRED_FIELDS:
            if field not in config:
                raise ValueError(f"Missing required field: '{field}'")

        return config

    except FileNotFoundError:
        raise FileNotFoundError(f"Config file '{config_path}' not found.")

    except yaml.YAMLError as e:
        raise ValueError(f"Invalid YAML format: {e}")