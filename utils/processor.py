import pandas as pd


def calculate_rolling_mean(df: pd.DataFrame, window: int) -> pd.DataFrame:
    """
    Calculate rolling mean of the close column.
    """

    df = df.copy()

    df["rolling_mean"] = (
        df["close"]
        .rolling(window=window)
        .mean()
    )

    return df


def generate_signal(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate binary signal.
    """

    df = df.copy()

    df["signal"] = (
        df["close"] > df["rolling_mean"]
    ).astype(int)

    return df