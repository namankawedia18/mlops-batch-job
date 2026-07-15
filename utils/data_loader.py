import pandas as pd
from io import StringIO


def load_dataset(file_path):
    """
    Load the dataset from a CSV file.
    Supports malformed CSVs where each line is wrapped in quotes.
    """

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    cleaned_lines = [
        line.strip()[1:-1]
        if line.strip().startswith('"') and line.strip().endswith('"')
        else line.strip()
        for line in lines
    ]

    csv_text = "\n".join(cleaned_lines)

    return pd.read_csv(StringIO(csv_text))