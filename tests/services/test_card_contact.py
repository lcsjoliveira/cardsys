import pytest
import unittest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

from services.dmcard_contact import DMCardContactService
from tests.fixtures.card_contact_fixture import (
    DMCARD_ASSOCIATED_RESPONSE,
    DMCARD_ASSOCIATED_RESPONSE_PARSED,
    DMCARD_ASSOCIATED_RESPONSE_ERROR
)


class TestDMCardContactService(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        """ Injection of mock """
        self.mocker = mocker

    def test_card_contact_successfully(self):
        self.mocker.patch.object(
            Requests,
            'get',
            return_value=DMCARD_ASSOCIATED_RESPONSE
        )
        result = DMCardContactService.get_card_contact(tax_id='00000000191')
        assert result == DMCARD_ASSOCIATED_RESPONSE_PARSED

    def test_card_contact_failure_request_error(self):
        self.mocker.patch.object(
            Requests,
            'get',
            side_effect=RequestError(
                code='404',
                body=''
            )
        )
        with self.assertRaises(RequestError):
            DMCardContactService.get_card_contact(tax_id='00000000191')

    def test_card_contact_failure_data_error(self):
        self.mocker.patch.object(
            Requests,
            'get',
            return_value=DMCARD_ASSOCIATED_RESPONSE_ERROR
        )
        with self.assertRaises(RequestError):
            DMCardContactService.get_card_contact(tax_id='00000000191')
