import logging

from pathlib import Path
from datetime import datetime


def get_logger(name: str, 
               logs_dir:str = "logs", 
               level: int = logging.INFO
               ) -> logging.Logger:

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.propagate = False

    if not logger.handlers:
        directory = Path(logs_dir)
        directory.mkdir(parents=True, exist_ok=True)

        log_file = directory / (f"log_{datetime.now().strftime('%Y-%m-%d')}.log")

        handler = logging.FileHandler(
            log_file,
            encoding="utf-8"
        )

        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


