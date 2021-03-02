import unittest

import pytest
from utilslib.exceptions.server import ServerException

from connections.dmcard import DMCardConnection
from tests.fixtures.card_service_fixture import CARD_LIST
import settings


class DmCardConnectionTest(unittest.TestCase):

    mocker = None

    def setUp(self):
        self.mocker.patch.object(settings, "DM_CARD_API_URL", 'https://anyserver.com')

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_dmcard_connection_success_return_card_list(self):
        self.mocker.patch.object(DMCardConnection, 'get', return_value=CARD_LIST)
        tax_id = '00000000191'
        dmcard_connection = DMCardConnection(host=settings.DM_CARD_API_URL)

        cards = dmcard_connection.get_cards(
            tax_id=tax_id
        )

        assert cards[0]['card'] == '6048 **** **** 5777'
        assert cards[0]['company_name'] == 'FARMACONDE'
        assert cards[1]['card'] == '6048 **** **** 3800'
        assert cards[1]['company_name'] == 'FARMACONDE'

    def test_dmcard_connection_fail_raise_exception(self):
        self.mocker.patch.object(DMCardConnection, 'get', side_effect=Exception)
        tax_id = '00000000191'
        dmcard_connection = DMCardConnection(host=settings.DM_CARD_API_URL)

        with pytest.raises(ServerException):
            dmcard_connection.get_cards(
                tax_id=tax_id
            )
