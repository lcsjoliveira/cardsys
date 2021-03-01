import unittest

import pytest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

from services.api.card_service import CardService, RetrieveCardFailedException, InvalidCardNumberException
from tests.fixtures import card_service_fixture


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
        card_list_mock = self.mocker.patch(
            'utilslib.base_request.External.complexity_general_request',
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
        whitelist_mock = self.mocker.patch(
            'services.api.whitelist_service.WhiteListService.tax_id_in_whitelist',
            return_value=True
        )
        card_mock = self.mocker.patch(
            'utilslib.base_request.External.complexity_general_request',
            return_value=card_service_fixture.mock_card_response()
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
        assert customer_cards[0]["status"] == "B", "get customer cards isn't working properly"

        assert customer_cards[1]["card"] == "6048 **** **** 3800", "get customer cards isn't working properly"
        assert customer_cards[1]["better_shop_day"] == 14, "get customer cards isn't working properly"
        assert customer_cards[1]["total_limit"] == 550.00, "get customer cards isn't working properly"
        assert customer_cards[1]["used_limit"] == 27.89, "get customer cards isn't working properly"
        assert customer_cards[1]["company_id"] == 24, "get customer cards isn't working properly"
        assert customer_cards[1]["company_name"] == "FARMACONDE", "get customer cards isn't working properly"
        assert customer_cards[1]["status"] == "L", "get customer cards isn't working properly"
        whitelist_mock.assert_called()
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

    def test_tax_id_in_whitelist_should_return_a_list_of_cards(self):
        """
        Test if tax id is in whitelist
        """
        card_mock = self.mocker.patch(
            'utilslib.base_request.External.complexity_general_request',
            return_value=card_service_fixture.mock_card_response()
        )
        whitelist_mock = self.mocker.patch(
            'services.api.whitelist_service.WhiteListService.tax_id_in_whitelist',
            return_value=True
        )

        tax_id = "42623529515"
        card_interface = CardService()

        customer_cards = card_interface.get_customer_cards_by_tax_id(tax_id)

        assert customer_cards == card_service_fixture.mock_card_response()
        card_mock.assert_called()
        whitelist_mock.assert_called()

    def test_tax_id_not_in_whitelist_should_return_empty_response(self):
        """
        Test if tax id is in whitelist
        """
        whitelist_mock = self.mocker.patch(
            'services.api.whitelist_service.WhiteListService.tax_id_in_whitelist',
            return_value=False
        )

        tax_id = "42623529515"
        card_interface = CardService()
        customer_cards = card_interface.get_customer_cards_by_tax_id(tax_id)

        assert customer_cards == []
        whitelist_mock.assert_called()

    def test_should_raise_cannot_change_card_expire_invoice(self):
        card_mock = self.mocker.patch.object(Requests, 'put', side_effect=RequestError(
            code='400', body="{'message': "
            "'Erro ao alterar data de vencimento do cartão: Já foi feita uma alteração recente.'}"
        ))

        card_id = "1234"
        card_interface = CardService()

        with self.assertRaises(RequestError):
            card_interface.update_card_invoice_expiration_date(card_id, '11')
        card_mock.assert_called()

    def test_should_raise_invalid_card_number_exception_on_change_card_expire_invoice(self):
        card_id = "123abc"
        card_interface = CardService()

        with self.assertRaises(InvalidCardNumberException):
            card_interface.update_card_invoice_expiration_date(card_id, '11')

    def test_should_change_card_expire_invoice(self):
        card_mock = self.mocker.patch.object(Requests, 'put', return_value={
            "DiaVencimento": 15
        })

        card_id = "1234"
        card_interface = CardService()

        expire_invoice_new_date = card_interface.update_card_invoice_expiration_date(card_id, '15')
        assert expire_invoice_new_date['invoice_expiration'] == 15
        card_mock.assert_called()
