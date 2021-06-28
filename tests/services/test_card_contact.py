import pytest
import unittest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

from connections.dmcard import DMCardConnection
from services.dmcard_contact import DMCardContactService
from tests.fixtures.card_contact_fixture import (
    DMCARD_CONTACT_RESPONSE,
    DMCARD_CONTACT_RESPONSE_PARSED,
    DMCARD_CONTACT_RESPONSE_ERROR
)
from tests.fixtures.card_service_fixture import CARD_LIST_CLIENT_L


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
            return_value=DMCARD_CONTACT_RESPONSE
        )
        card_list_mock = self.mocker.patch.object(
            DMCardConnection,
            'get_cards',
            return_value=CARD_LIST_CLIENT_L
        )
        result = DMCardContactService.get_card_contact(card_id='2550567_4533765', tax_id='00000000191')
        assert result == DMCARD_CONTACT_RESPONSE_PARSED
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
            DMCardConnection,
            'get_cards',
            return_value=CARD_LIST_CLIENT_L
        )
        contact = DMCardContactService.get_card_contact(card_id='2550567_4533765', tax_id='00000000191')
        assert contact == {'email': None, 'phone': None}

        contact_mock.assert_called()
        card_list_mock.assert_called()

    def test_card_contact_failure_data_error(self):
        contact_mock = self.mocker.patch.object(
            Requests,
            'get',
            return_value=DMCARD_CONTACT_RESPONSE_ERROR
        )
        card_list_mock = self.mocker.patch.object(
            DMCardConnection,
            'get_cards',
            return_value=CARD_LIST_CLIENT_L
        )
        contact = DMCardContactService.get_card_contact(card_id='2550567_4533765', tax_id='00000000191')
        assert contact == {'email': None, 'phone': None}

        contact_mock.assert_called()
        card_list_mock.assert_called()
