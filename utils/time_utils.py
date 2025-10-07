"""
Time utility functions for interval conversion.

This module provides functions for converting time intervals
to different formats.
"""

from custom_exceptions.invalid_arguments import InvalidArgumentError


def interval_to_milliseconds(interval: str) -> int:
    """
    Convert a Binance interval string to milliseconds.

    Parameters
    ----------
    interval : str
        Interval string (e.g., '1m', '5m', '1h', '1d').

    Returns
    -------
    int
        Interval in milliseconds.

    Raises
    ------
    InvalidArgumentError
        If the interval format is invalid.
    """
    # Define conversion factors
    time_units = {
        's': 1000,      # seconds to milliseconds
        'm': 60 * 1000, # minutes to milliseconds
        'h': 60 * 60 * 1000,  # hours to milliseconds
        'd': 24 * 60 * 60 * 1000,  # days to milliseconds
        'w': 7 * 24 * 60 * 60 * 1000,  # weeks to milliseconds
    }

    if not interval or len(interval) < 2:
        raise InvalidArgumentError(f"Invalid interval format: {interval}")

    # Extract number and unit
    try:
        number = int(interval[:-1])
        unit = interval[-1].lower()
    except ValueError as exc:
        raise InvalidArgumentError(f"Invalid interval format: {interval}") from exc

    if unit not in time_units:
        raise InvalidArgumentError(f"Invalid time unit: {unit}")

    return number * time_units[unit]