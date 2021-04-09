import unittest

import pytest
from utilslib.exceptions.validations import RequiredFieldsError, InvalidFieldValueError

from validations.payload import PayloadValidation


class TestPayloadValidation(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        self.mocker = mocker

    def test_valid_payload_sms(self):
        payload = {
            'card_end': '6520',
            'type': 'sms'
        }
        self.assertTrue(PayloadValidation().payload_temporary_password(data=payload))

    def test_valid_payload_email(self):
        payload = {
            'card_end': '6520',
            'type': 'email'
        }
        self.assertTrue(PayloadValidation().payload_temporary_password(data=payload))

    def test_invalid_payload_required_fields(self):
        payload = {
            'card_end': '6520'
        }
        with pytest.raises(RequiredFieldsError):
            PayloadValidation().payload_temporary_password(
                data=payload
            )

    def test_invalid_payload_invalid_field_type(self):
        payload = {
            'card_end': 1234,
            'type': 'email'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_temporary_password(
                data=payload
            )

    def test_invalid_payload_invalid_field_len(self):
        payload = {
            'card_end': '12345',
            'type': 'email'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_temporary_password(
                data=payload
            )

    def test_invalid_payload_invalid_field_not_digit(self):
        payload = {
            'card_end': '1a3b',
            'type': 'email'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_temporary_password(
                data=payload
            )

    def test_invalid_payload_invalid_field_type_text(self):
        payload = {
            'card_end': '1234',
            'type': 'invalid'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_temporary_password(
                data=payload
            )
