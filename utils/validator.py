import pandas as pd

REQUIRED_COLUMNS = ["close"]


def validate_dataset(df: pd.DataFrame):
    """
    Validate the loaded dataset.
    """

    if df.empty:
        raise ValueError("Dataset is empty.")

    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            raise ValueError(f"Missing required column: '{column}'")