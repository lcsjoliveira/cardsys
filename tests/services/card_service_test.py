import unittest

import pytest
from utilslib.exceptions.server import (
    RequestError
)

from exceptions.card import DoesNotBelongException
from exceptions.dmcard import RecentlyChangedDueDate
from tests.fixtures.card_service_fixture import CARD_LIST, DETAILS_EXPECTED
from connections.dmcard import DMCardConnection
from services.dmcard_contact import DMCardContactService
from utilslib.connections.base_request import Requests
from services.card_service import (
    CardService,
    RetrieveCardFailedException,
    InvalidCardNumberException
)
from tests.fixtures import card_service_fixture
from utils.system_messages import (
    TEMPORARY_PASSWORD_ALREADY_SENT,
    TEMPORARY_PASSWORD_SUCCESSFULLY_SENT
)


class CardServiceTest(unittest.TestCase):  # pylint: disable=R0904
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        """ Injection of mock """
        self.mocker = mocker

    def test_should_return_a_list_of_card_transactions(self):
        """
        Test list of card transactions
        """
        card_list_mock = self.mocker.patch.object(
            Requests,
            'get',
            return_value=card_service_fixture.mock_card_invoice_http_call()
        )

        tax_id = "42623529515"
        card_id = "0148"
        date = "202001"

        card_interface = CardService()

        customer_cards = card_interface.get_card_transactions(tax_id, card_id, date)

        assert customer_cards[0]["value"] == 179.8, "get customer cards isn't working properly"
        assert customer_cards[0]["type"] == "d", "get customer cards isn't working properly"
        assert customer_cards[0][
            "description"] == "COMPRA NO PARCELADO (4/6)", "get customer cards isn't working properly"
        assert customer_cards[0]["invoice_code"] == "NULL", "get customer cards isn't working properly"
        assert customer_cards[0]["date"] == "22/10/2019", "get customer cards isn't working properly"
        card_list_mock.assert_called()

    def test_none_tax_id_should_raise_was_not_possible_retrieve_card_transactions(self):
        """
        Test raise retrieve card transactions
        """
        tax_id = None
        card_id = "0148"
        date = "202001"
        card_interface = CardService()

        with self.assertRaises(RetrieveCardFailedException):
            card_interface.get_card_transactions(tax_id, card_id, date)

    def test_non_digit_card_id_should_raise_invalid_card_number(self):
        """
        Test if a card id has letters
        """
        tax_id = "42623529515"
        card_id = "01f48"
        date = "202001"
        card_interface = CardService()

        with self.assertRaises(InvalidCardNumberException):
            card_interface.get_card_transactions(tax_id, card_id, date)

    def test_more_digits_card_id_should_raise_invalid_card_number(self):
        """
        Test if a card id has wrong size
        """
        tax_id = "42623529515"
        card_id = "44342"
        date = "202001"
        card_interface = CardService()

        with self.assertRaises(InvalidCardNumberException):
            card_interface.get_card_transactions(tax_id, card_id, date)

    def test_should_return_a_list_of_cards(self):
        """
        Test list of cards
        """
        card_mock = self.mocker.patch.object(
            DMCardConnection,
            'get',
            return_value=CARD_LIST
        )

        tax_id = "42623529515"
        card_interface = CardService()

        customer_cards = card_interface.get_customer_cards_by_tax_id(tax_id)

        assert customer_cards[0]["card"] == "6048 **** **** 5777", "get customer cards isn't working properly"
        assert customer_cards[0]["better_shop_day"] == 14, "get customer cards isn't working properly"
        assert customer_cards[0]["total_limit"] == 550.00, "get customer cards isn't working properly"
        assert customer_cards[0]["used_limit"] == 27.89, "get customer cards isn't working properly"
        assert customer_cards[0]["company_id"] == 24, "get customer cards isn't working properly"
        assert customer_cards[0]["company_name"] == "FARMACONDE", "get customer cards isn't working properly"
        assert customer_cards[0]["status"] == "temporary_block", "get customer cards isn't working properly"

        assert customer_cards[1]["card"] == "6048 **** **** 3800", "get customer cards isn't working properly"
        assert customer_cards[1]["better_shop_day"] == 14, "get customer cards isn't working properly"
        assert customer_cards[1]["total_limit"] == 550.00, "get customer cards isn't working properly"
        assert customer_cards[1]["used_limit"] == 27.89, "get customer cards isn't working properly"
        assert customer_cards[1]["company_id"] == 24, "get customer cards isn't working properly"
        assert customer_cards[1]["company_name"] == "FARMACONDE", "get customer cards isn't working properly"
        assert customer_cards[1]["status"] == "temporary_block", "get customer cards isn't working properly"
        card_mock.assert_called()

    def test_none_tax_id_should_raise_was_not_possible_retrieve_cards(self):
        """
        Test raise retrieve cards
        """
        tax_id = None
        card_interface = CardService()

        with self.assertRaises(RetrieveCardFailedException):
            card_interface.get_customer_cards_by_tax_id(tax_id)

    def test_invalid_tax_id_should_raise_was_not_possible_retrieve_cards(self):
        """
        Test invalid tax id
        """
        tax_id = "invalid_tax_id_123"
        card_interface = CardService()

        with self.assertRaises(RetrieveCardFailedException):
            card_interface.get_customer_cards_by_tax_id(tax_id)

    def test_change_card_password_successfully(self):
        self.mocker.patch.object(DMCardConnection, 'put', return_value=None)
        self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=CARD_LIST
        )
        tax_id = "00000000191"
        card_id = "1439542:2101826"
        payload = {
            "current_password": "576212",
            "new_password": "325445"
        }

        password_updated = CardService().update_card_password(
            payload=payload,
            card_id=card_id,
            tax_id=tax_id
        )

        assert password_updated == CARD_LIST[0]

    def test_should_raise_cannot_change_card_expire_invoice(self):
        card_mock = self.mocker.patch.object(
            Requests,
            'put',
            return_value={
                'descricao': 'Seu vencimento já foi alterado recentemente. Você poderá alterar novamente a partir do '
                             'dia 25/09/2021',
                'diaVencimento': 0,
                'melhorDiaCompra': 0
            }

        )
        self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '4286275_6519123'}]
        )

        card_id = '4286275_6519123'
        tax_id = '64085946030'
        card_interface = CardService()

        with self.assertRaises(RecentlyChangedDueDate):
            card_interface.update_card_invoice_expiration_date(
                card_id=card_id,
                expiration_day='11',
                tax_id=tax_id
            )
        card_mock.assert_called()

    def test_should_raise_request_error_cannot_change_card_expire_invoice(self):
        card_mock = self.mocker.patch.object(
            Requests,
            'put',
            side_effect=RequestError(
                code='400',
                body=''
            )
        )
        self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '4286275_6519123'}]
        )

        card_id = '4286275_6519123'
        tax_id = '64085946030'
        card_interface = CardService()

        with self.assertRaises(RequestError):
            card_interface.update_card_invoice_expiration_date(
                card_id=card_id,
                expiration_day='11',
                tax_id=tax_id
            )
        card_mock.assert_called()

    def test_should_change_card_expire_invoice(self):
        card_mock = self.mocker.patch.object(
            Requests,
            'put',
            return_value={
                'descricao': '',
                'diaVencimento': 15,
                'melhorDiaCompra': 28
            }
        )
        self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '4286275_6519123'}]
        )

        card_id = '4286275_6519123'
        tax_id = '64085946030'
        card_interface = CardService()

        expire_invoice_new_date = card_interface.update_card_invoice_expiration_date(
            card_id=card_id,
            expiration_day='15',
            tax_id=tax_id
        )
        assert expire_invoice_new_date['invoice_expiration'] == 15
        card_mock.assert_called()

    def test_temporary_password_already_sent(self):
        card_mock = self.mocker.patch.object(
            Requests,
            'get',
            return_value={
                'status': False,
                'mensagem': 'A contra-senha já foi enviada. \n'
                            'Caso não tenha recebido, entre em contato com o 0800 702 5004'
            }
        )

        card_id = '4286275:6519123'
        tax_id = '64085946030'
        payload = {'card_end': '6520', 'type': 'sms'}
        card_interface = CardService()

        message = card_interface.temporary_password(
            payload=payload,
            card_id=card_id,
            tax_id=tax_id
        )
        assert message == TEMPORARY_PASSWORD_ALREADY_SENT
        card_mock.assert_called()

    def test_temporary_password_successfully_sent(self):
        card_mock = self.mocker.patch.object(
            Requests,
            'get',
            return_value={
                'status': True,
                'mensagem': 'Caso não receba a contra-senha em até 10 minutos, '
                            'entre em contato com o nosso SAC pelo chat.'
            }
        )

        card_id = '4286275:6519123'
        tax_id = '64085946030'
        payload = {'card_end': '4149', 'type': 'email'}
        card_interface = CardService()

        message = card_interface.temporary_password(
            payload=payload,
            card_id=card_id,
            tax_id=tax_id
        )
        assert message == TEMPORARY_PASSWORD_SUCCESSFULLY_SENT
        card_mock.assert_called()

    def test_should_raise_request_error_temporary_password(self):
        card_mock = self.mocker.patch.object(
            Requests,
            'get',
            side_effect=RequestError(
                code='400',
                body=''
            )
        )

        card_id = '4286275:6519123'
        tax_id = '64085946030'
        payload = {'card_end': '4149', 'type': 'email'}
        card_interface = CardService()

        with self.assertRaises(RequestError):
            card_interface.temporary_password(
                payload=payload,
                card_id=card_id,
                tax_id=tax_id
            )
        card_mock.assert_called()

    def test_get_details_should_raise_request_error(self):
        details_mock = self.mocker.patch.object(
            Requests,
            'get',
            side_effect=RequestError(
                code='400',
                body=''
            )
        )
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        card_id = '1290543_4533547'
        tax_id = '64085946030'
        card_interface = CardService()

        with self.assertRaises(RequestError):
            card_interface.get_details(
                card_id=card_id,
                tax_id=tax_id
            )
        details_mock.assert_called()
        card_list_mock.assert_called()

    def test_get_details_should_raise_request_error_value(self):
        details_mock = self.mocker.patch.object(
            Requests,
            'get',
            return_value={'Pepe': 'Argento'}
        )
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        card_id = '1290543_4533547'
        tax_id = '64085946030'
        card_interface = CardService()

        with self.assertRaises(RequestError):
            card_interface.get_details(
                card_id=card_id,
                tax_id=tax_id
            )
        details_mock.assert_called()
        card_list_mock.assert_called()

    def test_get_details_should_raise_does_not_belong(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '4533547_1290543', 'card': '6048 **** **** 5480'}]
        )
        card_id = '1290543_4533547'
        tax_id = '64085946030'
        card_interface = CardService()

        with self.assertRaises(DoesNotBelongException):
            card_interface.get_details(
                card_id=card_id,
                tax_id=tax_id
            )
        card_list_mock.assert_called()

    def test_get_details_successfully(self):
        details_mock = self.mocker.patch.object(
            Requests,
            'get',
            return_value={
                'always_bill_by_email': False,
                'bill_by_email_active': True,
                'blocked_password': False
            }
        )
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        card_contact_mock = self.mocker.patch.object(
            DMCardContactService,
            'get_card_contact',
            return_value={
                'phone': '2799*****97',
                'email': 'and************@gm***.com'
            })
        card_id = '1290543_4533547'
        tax_id = '64085946030'
        card_interface = CardService()
        details = card_interface.get_details(
            card_id=card_id,
            tax_id=tax_id
        )
        assert details == DETAILS_EXPECTED
        details_mock.assert_called()
        card_list_mock.assert_called()
        card_contact_mock.assert_called()

    def test_should_subscribe_card_to_ecoinvoice(self):
        self.mocker.patch.object(Requests, 'put', return_value={})
        self.mocker.patch.object(
            Requests,
            'get',
            return_value={
                "phone": "123",
                "email": "test@example.com",
            }
        )

        card_id = "celso russo mano"
        tax_id = "kd meu 1 centavo"

        card_service = CardService()

        subscribed = card_service.subscribe_card_to_ecoinvoice(
            tax_id=tax_id,
            card_id=card_id
        )

        assert subscribed is True
