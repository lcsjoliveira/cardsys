class RetrieveCardFailedException(Exception):
    """Raised when failed to communicate to card service external API"""


class InvalidCardNumberException(Exception):
    """Raised when payload has a invalid card number"""

class ParseCardException(Exception):
    """Raised when parse card failed"""
