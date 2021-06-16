import unittest

import pytest
from utilslib.exceptions.validations import RequiredFieldsError, InvalidFieldValueError

from validations.payload import PayloadValidation


class TestUnblockTokenPayloadValidation(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        self.mocker = mocker

    def test_valid_payload_unblock_token(self):
        payload = {
            'card_end': '1234',
            'expiration_date': '17/03'
        }
        self.assertTrue(PayloadValidation().payload_unblock_token(data=payload))

    def test_invalid_payload_required_fields(self):
        payload = {
            'title': 'Psychotron'
        }
        with pytest.raises(RequiredFieldsError):
            PayloadValidation().payload_unblock_token(
                data=payload
            )

    def test_invalid_payload_invalid_field_type(self):
        payload = {
            'card_end': '1234',
            'expiration_date': 1703
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_unblock_token(
                data=payload
            )

    def test_invalid_payload_invalid_field_len(self):
        payload = {
            'card_end': '12345',
            'expiration_date': '17/03'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_unblock_token(
                data=payload
            )

    def test_invalid_payload_invalid_field_not_digit(self):
        payload = {
            'card_end': '1a3b',
            'expiration_date': '17/03'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_unblock_token(
                data=payload
            )
