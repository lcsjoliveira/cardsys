import unittest

import pytest
from utilslib.exceptions.validations import RequiredFieldsError, InvalidFieldValueError

from validations.payload import PayloadValidation


class TestPasswordPayloadValidation(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        self.mocker = mocker

    def test_valid_payload_password_four(self):
        payload = {
            'password': '1234'
        }
        self.assertTrue(PayloadValidation().payload_validate_password(data=payload))

    def test_valid_payload_password_six(self):
        payload = {
            'password': '123456'
        }
        self.assertTrue(PayloadValidation().payload_validate_password(data=payload))

    def test_invalid_payload_required_fields(self):
        payload = {
            'card_end': '6520'
        }
        with pytest.raises(RequiredFieldsError):
            PayloadValidation().payload_validate_password(
                data=payload
            )

    def test_invalid_payload_invalid_field_type(self):
        payload = {
            'password': 1234
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_validate_password(
                data=payload
            )

    def test_invalid_payload_invalid_field_len(self):
        payload = {
            'password': '12345'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_validate_password(
                data=payload
            )

    def test_invalid_payload_invalid_field_not_digit(self):
        payload = {
            'password': '1a3b'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_validate_password(
                data=payload
            )
