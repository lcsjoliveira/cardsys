class RetrieveCardFailedException(Exception):
    """Raised when failed to communicate to card service external API"""


class InvalidCardNumberException(Exception):
    """Raised when payload has a invalid card number"""


class DMCardCVCException(Exception):
    """Raised if communicate to DMCard CVC returned different response that was expected"""
