import logging
import os


def setup_logger(log_file):

    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    logger = logging.getLogger("mlops")

    logger.handlers.clear()

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler(
        log_file,
        mode="w",
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger