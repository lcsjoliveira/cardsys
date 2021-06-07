import unittest

import pytest
from parsers.dmcard.dmcard import DMCardParser
from tests.fixtures.unblock_token_fixture import RESPONSE, RESPONSE_EMPTY_CELLPHONE, RESPONSE_NOT_MESSAGE, PAYLOAD


class DMCardParserUnblockTokenTest(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_extract_cellphone_successfully(self):
        response = RESPONSE
        data = DMCardParser().extract_cellphone(response=response)
        assert data == {'cellphone': '***45900'}

    def test_extract_cellphone_empty_cellphone(self):
        response = RESPONSE_EMPTY_CELLPHONE
        data = DMCardParser().extract_cellphone(response=response)
        assert data == {'cellphone': ''}

    def test_extract_cellphone_not_message(self):
        response = RESPONSE_NOT_MESSAGE
        data = DMCardParser().extract_cellphone(response=response)
        assert data == {'cellphone': ''}

    def test_unblock_permanent_cache_payload(self):
        response = RESPONSE
        payload = PAYLOAD
        unblock_permanent_cache_payload = DMCardParser().unblock_permanent_cache_payload(
            payload=payload,
            response=response
        )
        assert unblock_permanent_cache_payload == {
            'card_number': '6048910243977537',
            'expiration_date': '1703'
        }
