import pytest
import unittest
from utilslib.exceptions.server import (
    ServerException,
    RequestError
)

import settings
from connections.dmcard import DMCardConnection
from tests.fixtures.card_service_fixture import CARD_LIST


class DmCardConnectionTest(unittest.TestCase):
    mocker = None

    def setUp(self):
        self.mocker.patch.object(settings, "DM_CARD_PROXY_API_URL", 'https://anyserver.com')
        self.mocker.patch.object(settings, "DM_CARD_PROXY_API_3_URL", 'https://anyserver.com')

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_dmcard_connection_success_return_card_list(self):
        self.mocker.patch.object(DMCardConnection, 'get', return_value=CARD_LIST)
        tax_id = '00000000191'
        dmcard_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)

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
        dmcard_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)

        with pytest.raises(ServerException):
            dmcard_connection.get_cards(
                tax_id=tax_id
            )

    def test_dmcard_connection_success_update_password(self):
        self.mocker.patch.object(DMCardConnection, 'put', return_value=None)
        fake_data = {
            "current_password": "576212",
            "new_password": "325445",
            "card_end": "1234"
        }
        card_id = "compre OIBR3 e PETR4 apenas"
        tax_id = "00000000191"

        dmcard_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)

        updated = dmcard_connection.update_card_password(
            payload=fake_data,
            card_id=card_id,
            tax_id=tax_id
        )

        assert updated

    def test_dmcard_connection_raise_exception_update_password_fail(self):
        self.mocker.patch.object(DMCardConnection, 'put', side_effect=Exception)
        fake_data = {
            "current_password": "576212",
            "new_password": "325445",
            "card_end": "1234"
        }
        card_id = "compre na alta e venda na baixa"
        tax_id = "00000000191"

        dmcard_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)

        with pytest.raises(ServerException):
            dmcard_connection.update_card_password(
                payload=fake_data,
                card_id=card_id,
                tax_id=tax_id
            )

    def test_get_invoices_failure_invoke_exception_to_empty_response(self):
        self.mocker.patch.object(DMCardConnection, 'get', return_value=[])

        card_id = "O Biden ta taxando renda variável bicho"
        tax_id = "00000000191"

        dmcard_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)

        with pytest.raises(RequestError):
            dmcard_connection.get_invoices(
                card_id=card_id,
                tax_id=tax_id
            )

    def test_update_email_success(self):
        self.mocker.patch.object(DMCardConnection, 'put', return_value={})

        dmcard_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        updated_email = dmcard_connection.update_email(
            tax_id="vamosrezaropainosso",
            card_id="cartão de brinks",
            email="xaolincurandeirodeporco@imeio.com",
        )

        assert updated_email is True

    def test_subscrive_ecoinvoice_success(self):
        self.mocker.patch.object(DMCardConnection, 'put', return_value={})

        dmcard_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        payload = {
            "Email": "malandro é o cavalo marinho que se finge "
            "de peixe pra não ter que puxar carroça"
        }

        subscribed_ecoinvoice = dmcard_connection.subscribe_ecoinvoice(
            tax_id="invista em jogo do bicho",
            card_id="cartão de brinquedo",
            payload=payload,
        )

        assert subscribed_ecoinvoice is True
