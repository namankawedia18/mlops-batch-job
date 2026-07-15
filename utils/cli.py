import argparse


def parse_arguments():
    """
    Parse command-line arguments.
    """

    parser = argparse.ArgumentParser(
        description="MLOps Batch Job"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input CSV file"
    )

    parser.add_argument(
        "--config",
        required=True,
        help="Path to configuration YAML"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path to metrics JSON"
    )

    parser.add_argument(
        "--log-file",
        required=True,
        help="Path to log file"
    )

    return parser.parse_args()