"""Custom exceptions for invalid arguments."""


class InvalidArgumentError(Exception):
    """Exception raised for invalid arguments."""
    
    def __init__(self, message="Invalid argument provided"):
        self.message = message
        super().__init__(self.message)