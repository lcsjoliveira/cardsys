import re
from utilslib.exceptions.validations import InvalidFieldValueError
from utilslib.validations.base_validations import BaseValidations


class PayloadValidation:

    def __init__(self):
        self.base_validator = BaseValidations()

    def payload_temporary_password(self, data: dict) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.validations.RequiredFieldsError: Raises when some field is missing
                - utilslib.exceptions.validations.InvalidFieldValueError: Raises when some field value is invalid
        """
        invalid_fields = []
        self.base_validator.required_fields(['card_end', 'type'], data)
        card_end = data.get('card_end')
        type_ = data.get('type')

        if not isinstance(card_end, str) or not card_end.isdigit() or len(card_end) != 4:
            invalid_fields.append('card_end')

        if not isinstance(type_, str) or type_ not in {'sms', 'email'}:
            invalid_fields.append('type')

        if invalid_fields:
            raise InvalidFieldValueError(invalid_fields)

        return True

    def payload_validate_password(self, data: dict) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.validations.RequiredFieldsError: Raises when some field is missing
                - utilslib.exceptions.validations.InvalidFieldValueError: Raises when some field value is invalid
        """
        invalid_fields = []
        self.base_validator.required_fields(['password'], data)
        password = data.get('password')

        if not isinstance(password, str) or not password.isdigit() or not len(password) in {4, 6}:
            invalid_fields.append('password')

        if invalid_fields:
            raise InvalidFieldValueError(invalid_fields)

        return True

    def payload_unblock_permanent(self, data: dict) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.validations.RequiredFieldsError: Raises when some field is missing
                - utilslib.exceptions.validations.InvalidFieldValueError: Raises when some field value is invalid
        """
        invalid_fields = []
        self.base_validator.required_fields(['token'], data)
        token = data.get('token')

        if not isinstance(token, str) or not token.isdigit() or len(token) != 4:
            invalid_fields.append('token')

        if invalid_fields:
            raise InvalidFieldValueError(invalid_fields)

        return True

    def payload_unblock_token(self, data: dict) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.validations.RequiredFieldsError: Raises when some field is missing
                - utilslib.exceptions.validations.InvalidFieldValueError: Raises when some field value is invalid
        """
        invalid_fields = []
        self.base_validator.required_fields(['card_end', 'expiration_date'], data)
        card_end = data.get('card_end')
        expiration_date = data.get('expiration_date')

        if not isinstance(card_end, str) or not card_end.isdigit() or len(card_end) != 4:
            invalid_fields.append('card_end')

        if not isinstance(expiration_date, str) or len(expiration_date) != 5 or expiration_date.index('/') != 2:
            invalid_fields.append('expiration_date')

        if invalid_fields:
            raise InvalidFieldValueError(invalid_fields)

        return True

    @staticmethod
    def check_email(email: str):
        email_regex = re.compile(r'^[a-zA-Z0-9+._%\-+]{1,256}@[a-zA-Z0-9][a-zA-Z0-9\-]{0,64}'
                                 r'(\.[a-zA-Z0-9][a-zA-Z0-9\-]{0,25})+')
        if not bool(email_regex.match(email)):
            raise InvalidFieldValueError()
        return True
