class RetrieveCardFailedException(Exception):
    """Raised when failed to communicate to card service external API"""


class InvalidCardNumberException(Exception):
    """Raised when payload has a invalid card number"""


class InvalidCardStatusException(Exception):
    """Raised when parse card failed"""


class DoesNotBelongException(Exception):
    """Raised when card does not belong to the user"""


class TokenSmsExpiredException(Exception):
    """Raised when the information after ten minutes is no longer available"""
