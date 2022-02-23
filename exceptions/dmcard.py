from utils.system_messages import PERIOD_NOT_ALLOWED, UNABLE_TO_INCREASE_LIMIT_PERIOD_NOT_ALLOWED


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


class IncreasePeriodNotAllowed(Exception):
    """ Raised when time is not allowed to increase limit """

    def __init__(self):
        self.message = UNABLE_TO_INCREASE_LIMIT_PERIOD_NOT_ALLOWED
        self.data = {
            'start_time': '06:00',
            'end_time': '23:00'
        }


class PasswordValidationIsRequired(Exception):
    """ Raised when password has not been validated """


class NotPossibleChangeDueDate(Exception):
    """ Raise when trying to change due date with overdue invoice """

    def __init__(self, messages, data):
        self.messages = messages
        self.data = data
