import unittest

import pytest
from utilslib.exceptions.validations import RequiredFieldsError, InvalidFieldValueError

from validations.payload import PayloadValidation


class TestUnblockPermanentPayloadValidation(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        self.mocker = mocker

    def test_valid_payload_unblock_permanent(self):
        payload = {
            'token': '1234'
        }
        self.assertTrue(PayloadValidation().payload_unblock_permanent(data=payload))

    def test_invalid_payload_required_fields(self):
        payload = {
            'title': 'Ideando la fuga - V8'
        }
        with pytest.raises(RequiredFieldsError):
            PayloadValidation().payload_unblock_permanent(
                data=payload
            )

    def test_invalid_payload_invalid_field_type(self):
        payload = {
            'token': 1234
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_unblock_permanent(
                data=payload
            )

    def test_invalid_payload_invalid_field_len(self):
        payload = {
            'token': '12345'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_unblock_permanent(
                data=payload
            )

    def test_invalid_payload_invalid_field_not_digit(self):
        payload = {
            'token': '1a3b'
        }
        with pytest.raises(InvalidFieldValueError):
            PayloadValidation().payload_unblock_permanent(
                data=payload
            )
