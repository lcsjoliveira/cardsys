CRITICAL_ERROR = {"code": "C000", "message": "Unknown error"}
SERVICE_UNAVAILABLE = {"code": "C002", "message": "Service unavailable"}
PROBLEM_RETRIEVING_CARDS = {"code": "E077", "message": "Not possible retrieve customer's cards"}
PROBLEM_RETRIEVING_CARD_TRANSACTIONS = {"code": "E115",
                                        "message": "Não foi possivel obter a fatura, tente novamente mais tarde"}
INVALID_DATE_FORMAT = {'code': 'E031', 'message': "Invalid date format"}
INVALID_CARD_NUMBER = {'code': 'E149', 'message': "Card must be a 4 digit number"}
VALIDATED_CARD_PASSWORD = {'code': 'I013', 'message': 'Valid password'}
BLOCK_CARD = {'code': 'I026', 'message': 'Card successfully blocked'}
UNBLOCK_CARD = {'code': 'I027', 'message': 'Card successfully unblocked'}
CARD_NOT_FOUND = {'code': 'E235', 'message': 'Card not found'}
CVC_CARD = {'code': 'I028', 'message': 'CVC successfully obtained'}
PASSWORD_CARD_UPDATED = {'code': 'I029', 'message': 'Password updated successfully'}
CANNOT_CHANGE_CARD_INVOICE_EXPIRATION = {
    'code': 'E238',
    'message': "Error on update invoice expiration: a recent change was made. "
               "You will be able to change again from {expiration_date}"
}
COMUNICATION_ERROR = {
    "code": "E066",
    "message": "Error communicating to our server"
}
PERIOD_NOT_ALLOWED = {
    "code": "E242",
    "message": "Do not allow changing the expiration date between 00:00 and 06:00 due to the cutting process"
}
INVALID_PASSWORD_THREE_ATTEMPT = {'code': 'E272', 'message': 'Invalid password, three attempts left'}
INVALID_PASSWORD_TWO_ATTEMPTS = {'code': 'E270', 'message': 'Invalid password, two attempts left'}
INVALID_PASSWORD_ONE_ATTEMPT = {'code': 'E271', 'message': 'Invalid password, one attempt left'}
INVALID_PASSWORD = {
    1: INVALID_PASSWORD_ONE_ATTEMPT, 2: INVALID_PASSWORD_TWO_ATTEMPTS, 3: INVALID_PASSWORD_THREE_ATTEMPT
}
INVALID_CURRENT_PASSWORD_THREE_ATTEMPT = {'code': 'E273', 'message': 'Invalid current password, three attempt left'}
INVALID_CURRENT_PASSWORD_TWO_ATTEMPTS = {'code': 'E255', 'message': 'Invalid current password, two attempts left'}
INVALID_CURRENT_PASSWORD_ONE_ATTEMPT = {'code': 'E256', 'message': 'Invalid current password, one attempt left'}
INVALID_CURRENT_PASSWORD = {
    1: INVALID_CURRENT_PASSWORD_ONE_ATTEMPT,
    2: INVALID_CURRENT_PASSWORD_TWO_ATTEMPTS,
    3: INVALID_CURRENT_PASSWORD_THREE_ATTEMPT
}
PASSWORD_CANNOT_BE_BIRTH_DATE = {'code': 'E257', 'message': 'New password cannot be birth date'}
PASSWORD_CANNOT_BE_THE_SAME = {'code': 'E258', 'message': 'New password cannot be the same as the current'}
NEW_PASSWORD_IS_INVALID = {'code': 'E259', 'message': 'New password is invalid'}
PASSWORD_BLOCKED_TOO_MANY_ATTEMPTS = {'code': 'E254', 'message': 'Password blocked due to too many invalid access '
                                                                 'attempts'}
TEMPORARY_PASSWORD_SUCCESSFULLY_SENT = {'code': 'I030', 'message': 'Temporary password successfully sent'}
TEMPORARY_PASSWORD_ALREADY_SENT = {'code': 'I031', 'message': 'Temporary password already sent'}
INVALID_VALUE = {'code': 'E075', 'message': 'Invalid value to key'}
MISSING_REQUIRED_FIELDS = {'code': 'E019', 'message': 'Missing required field'}
CARD_CONTACT_NOT_FOUND = {'code': 'E245', 'message': 'Card contact data not found'}
UNABLE_TO_CHANGE_PASSWORD = {
    'code': 'E246',
    'message': 'It was not possible to change your password because your card is blocked'
}
INCREASE_LIMIT = {'code': 'I032', 'message': 'Limit increased by {value}'}
UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST = {
    'code': 'E248',
    'message': 'Unable to increase limit now due to recent request, wait {days} days before attempting again'
}
UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD = {
    'code': 'E249',
    'message': 'Unable to increase limit now due to recently created card, wait {days} days before attempting again'
}
UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID = {
    'code': 'E250',
    'message': 'Unable to increase limit now, user only paid {invoices_paid} of 4 invoices required to to increase '
               'limit'
}
UNABLE_TO_INCREASE_LIMIT_NINETY_DAYS = {
    'code': 'E251',
    'message': 'Unable to increase limit now, wait {days} days before attempting again'
}
UNABLE_TO_INCREASE_LIMIT_PERIOD_NOT_ALLOWED = {
    'code': 'E252',
    'message': 'Period not allowed, must be between {start_time} and {end_time}'
}
UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM = {
    'code': 'E253',
    'message': 'Unable to increase limit now, reached the maximum available limit'
}
ESTABLISHMENT_DOES_NOT_ALLOW_LIMIT_INCREASE = {
    'code': 'E260',
    'message': 'Card {name} currently does not allow increase limit requests'
}
INVALID_CARD = {'code': 'E262', 'message': 'Invalid card! Please contact SAC.'}
CANCELED_CARD = {'code': 'E263', 'message': 'Card canceled! Please contact SAC.'}
MUST_RENEW_PASSWORD_REGISTRATION = {
    'code': 'E264',
    'message': 'Dear customer, it is necessary to go to the store to perform (re) registration of your password. '
               'Any questions in contact with the SAC'
}
INVALID_CARD_PASSWORD = {'code': 'E156', 'message': 'Invalid password'}
ONLY_ADMIN_ALLOWED = {'code': 'E247', 'message': 'Only administrator is allowed'}
PASSWORD_VALIDATION_IS_REQUIRED = {
    'code': 'E261',
    'message': 'Operation denied, a password validation is required'
}
UNBLOCK_PERMANENT_TOO_MANY_ATTEMPTS = {'code': 'E277', 'message': 'Unblock card exceeded number of attempts'}
UNBLOCK_PERMANENT_TWO_ATTEMPTS = {'code': 'E278', 'message': 'Invalid data, two attempts remaining'}
UNBLOCK_PERMANENT_ONE_ATTEMPT = {'code': 'E279', 'message': 'Invalid data, one attempt remaining'}
UNBLOCK_INVALID_DATA_CARD = {'code': 'E285', 'message': 'Invalid card number or expiration date'}
TOKEN_SMS_EXPIRED = {'code': 'E280', 'message': 'Token sms has been expired'}
UNBLOCK_TOKEN_TOO_MANY_ATTEMPTS = {
    'code': 'E281',
    'message': 'You have exceeded the number of attempts, please contact our customer service'
}
TOKEN_SMS_SENT = {'code': 'I035', 'message': 'SMS token sent successfully to {cellphone}'}
INVOICE_ACQUIRED = {
    'code': 'I034',
    'message': 'Ecoinvoice acquired!'
}
INVALID_PAYLOAD = {"code": "E002", "message": "Invalid payload"}
ECOINVOICE_NOT_POSSIBLE = {'code': 'E295', 'message': 'Unable to join eco-invoice'}
INVALID_EMAIL = {'code': 'E275', 'message': 'Email is invalid'}
EMAIL_IS_ALREADY_IN_USE = {'code': 'E298', 'message': 'This email is used by another user, try with another email'}
FAILED_TO_CHANGE_INVOICE_EXPIRE_DAY = {'code': 'E303', 'message': 'Failed to change card invoice expire day'}
CARD_NOT_UNBLOCKED = {'code': 'E311', 'message': 'Card not yet unblocked. Please contact Customer Service (SAC).'}
NOT_POSSIBLE_CHANGE_DUE_DATE = {
    'code': 'E320',
    'message': 'It is not possible to change the due date as there is an exist in delay invoice'}
