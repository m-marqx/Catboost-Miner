"""
Logging utility module.

This module provides functions for creating and configuring loggers.
"""

import logging


def create_logger(name: str, verbose: bool = False) -> logging.Logger:
    """
    Create a logger with standard configuration.

    Parameters
    ----------
    name : str
        Name of the logger.
    verbose : bool, optional
        Whether to set the logger to INFO level (True) or WARNING level (False).
        Default is False.

    Returns
    -------
    logging.Logger
        Configured logger instance.
    """
    logger = logging.getLogger(name)

    formatter = logging.Formatter(
        "%(levelname)s %(asctime)s: %(message)s", datefmt="%H:%M:%S"
    )

    handler = logging.StreamHandler()
    handler.setFormatter(formatter)

    if logger.hasHandlers():
        logger.handlers.clear()

    logger.addHandler(handler)
    logger.propagate = False

    if verbose:
        logger.setLevel(logging.INFO)
    else:
        logger.setLevel(logging.WARNING)

    return logger