CRITICAL_ERROR = {"code": "C000", "message": "Unknown error"}
SERVICE_UNAVAILABLE = {'code': 'C002', 'message': 'service unavailable'}
PROBLEM_RETRIEVING_CARDS = {"code": "E077", "message": "Not possible retrieve customer's cards"}
PROBLEM_RETRIEVING_CARD_TRANSACTIONS = {"code": "E115",
                                        "message": "Não foi possivel obter a fatura, tente novamente mais tarde"}
INVALID_DATE_FORMAT = {'code': 'E031', 'message': "Invalid date format"}
INVALID_CARD_NUMBER = {'code': 'E149', 'message': "Card must be a 4 digit number"}
CANNOT_CHANGE_CARD_INVOICE_EXPIRATION = {
    'code': 'E238',
    'message': "Error on update invoice expiration: a recent change was made"
}
COMUNICATION_ERROR = {
    "code": "E066",
    "message": "Error communicating to our server"
}
PERIOD_NOT_ALLOWED = {
    "code": "E242",
    "message": "Do not allow changing the expiration date between 00:00 and 06:00 due to the cutting process"
}
