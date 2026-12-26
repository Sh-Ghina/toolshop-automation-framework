
import logging
import os


def get_logger(name="toolshop"):
    """
    Create a logger that writes to console and a worker-specific file.
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Avoid adding duplicate handlers
    if logger.handlers:
        return logger

    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    # Get pytest-xdist worker ID, or use main for normal execution
    worker_id = os.environ.get("PYTEST_XDIST_WORKER", "main")

    log_file = os.path.join(
        log_dir,
        f"automation_{worker_id}.log"
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # File handler
    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
