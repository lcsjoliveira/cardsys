import pytest
import unittest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

from services.dmcard_contact import DMCardContactService
from services.card_service import CardService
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
        contact_mock = self.mocker.patch.object(
            Requests,
            'get',
            return_value=DMCARD_ASSOCIATED_RESPONSE
        )
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        result = DMCardContactService.get_card_contact(card_id='1290543_4533547', tax_id='00000000191')
        assert result == DMCARD_ASSOCIATED_RESPONSE_PARSED
        contact_mock.assert_called()
        card_list_mock.assert_called()

    def test_card_contact_failure_request_error(self):
        contact_mock = self.mocker.patch.object(
            Requests,
            'get',
            side_effect=RequestError(
                code='404',
                body=''
            )
        )
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        with self.assertRaises(RequestError):
            DMCardContactService.get_card_contact(card_id='1290543_4533547', tax_id='00000000191')
        contact_mock.assert_called()
        card_list_mock.assert_called()

    def test_card_contact_failure_data_error(self):
        contact_mock = self.mocker.patch.object(
            Requests,
            'get',
            return_value=DMCARD_ASSOCIATED_RESPONSE_ERROR
        )
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        with self.assertRaises(RequestError):
            DMCardContactService.get_card_contact(card_id='1290543_4533547', tax_id='00000000191')
        contact_mock.assert_called()
        card_list_mock.assert_called()
