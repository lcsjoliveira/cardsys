from utils.system_messages import PERIOD_NOT_ALLOWED


class RetrieveCardFailedException(Exception):
    """Raised when failed to communicate to card service external API"""


class InvalidCardNumberException(Exception):
    """Raised when payload has a invalid card number"""


class ChangeInvoiceExpireException(Exception):
    """Raised when an error happens when try to change invoice expire day"""


class ChangePeriodNotAllowed(Exception):
    """ Raised when time is not allowed to update invoice day """

    def __init__(self):
        self.message = PERIOD_NOT_ALLOWED


class RecentlyChangedDueDate(Exception):
    """ Raised when recently changed due date """

    def __init__(self, messages, data):
        self.messages = messages
        self.data = data
