from utils.system_messages import PERIOD_NOT_ALLOWED


class RetrieveCardFailedException(Exception):
    """Raised when failed to communicate to card service external API"""


class InvalidCardNumberException(Exception):
    """Raised when payload has a invalid card number"""


class ChangeInvoiceExpireException(Exception):
    """Raised when an error happens when try to change invoice expire day"""


class ChangePeriodNotAllowed(Exception):
    """  """

    def __init__(self):
        self.message = PERIOD_NOT_ALLOWED
