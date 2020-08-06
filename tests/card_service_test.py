from services.api.card_service import CardService, RetrieveCardFailedException, InvalidCardNumberException
from unittest.mock import patch

import pytest
import settings
from services.api.whitelist_service import WhiteListService
settings.init()

MOCK_CARD_RESPONSE = [
    {
        "card": "6048 **** **** 5777",
        "better_shop_day": 14,
        "total_limit": 550.00,
        "used_limit": 27.89,
        "company_id": 24,
        "company_name": "FARMACONDE",
        "status": "B"
    },
    {
        "card": "6048 **** **** 3800",
        "better_shop_day": 14,
        "total_limit": 550.00,
        "used_limit": 27.89,
        "company_id": 24,
        "company_name": "FARMACONDE",
        "status": "L"
    }
]


@pytest.fixture
def mock_card_invoice_http_call():
    """
    Mock dmcard api request with card transactions
    """
    return {
        "lancamentos": [
            {
                "dataLancamento": "22/10/2019",
                "descricao": "COMPRA NO PARCELADO (4/6)",
                "valor": 179.8,
                "cartao": "0148",
                "tipoLancamento": "D",
                "codigoFatura": "NULL"
            },
            {
                "dataLancamento": "22/10/2019",
                "descricao": "COMPRA NO PARCELADO (5/6)",
                "valor": 179.8,
                "cartao": "0148",
                "tipoLancamento": "D",
                "codigoFatura": "NULL"
            }]
    }


@pytest.fixture
def mock_card_list_http_call():
    """
    Mock dmcard api request with card list
    """
    return [
        {
            "card": "6048 **** **** 5777",
            "better_shop_day": 14,
            "total_limit": 550.00,
            "used_limit": 27.89,
            "company_id": 24,
            "company_name": "FARMACONDE",
            "status": "B"
        },
        {
            "card": "6048 **** **** 3800",
            "better_shop_day": 14,
            "total_limit": 550.00,
            "used_limit": 27.89,
            "company_id": 24,
            "company_name": "FARMACONDE",
            "status": "L"
        }
    ]


@patch.object(CardService, 'complexity_general_request')
def test_should_return_a_list_of_card_transactions(request_mock, mock_card_invoice_http_call):  # pylint: disable=W0621
    """
    Test list of card transactions
    """
    request_mock.return_value = mock_card_invoice_http_call

    tax_id = "42623529515"
    card_id = "0148"
    date = "202001"

    card_interface = CardService()

    customer_cards = card_interface.get_card_transactions(tax_id, card_id, date)

    assert customer_cards[0]["value"] == 179.8, "get customer cards isn't working properly"
    assert customer_cards[0]["type"] == "d", "get customer cards isn't working properly"
    assert customer_cards[0]["description"] == "COMPRA NO PARCELADO (4/6)", "get customer cards isn't working properly"
    assert customer_cards[0]["invoice_code"] == "NULL", "get customer cards isn't working properly"
    assert customer_cards[0]["date"] == "22/10/2019", "get customer cards isn't working properly"


def test_none_tax_id_should_raise_was_not_possible_retrieve_card_transactions():
    """
    Test raise retrieve card transactions
    """
    tax_id = None
    card_id = "0148"
    date = "202001"
    card_interface = CardService()

    with pytest.raises(RetrieveCardFailedException):
        card_interface.get_card_transactions(tax_id, card_id, date)


def test_non_digit_card_id_should_raise_invalid_card_number():
    """
    Test if a card id has letters
    """
    tax_id = "42623529515"
    card_id = "01f48"
    date = "202001"
    card_interface = CardService()

    with pytest.raises(InvalidCardNumberException):
        card_interface.get_card_transactions(tax_id, card_id, date)


def test_more_digits_card_id_should_raise_invalid_card_number():
    """
    Test if a card id has wrong size
    """
    tax_id = "42623529515"
    card_id = "44342"
    date = "202001"
    card_interface = CardService()

    with pytest.raises(InvalidCardNumberException):
        card_interface.get_card_transactions(tax_id, card_id, date)


@patch.object(WhiteListService, 'tax_id_in_whitelist')
@patch.object(CardService, 'complexity_general_request')
def test_should_return_a_list_of_cards(request_mock, whitelist_mock):  # pylint: disable=W0621
    """
    Test list of cards
    """
    whitelist_mock.return_value = True
    request_mock.return_value = MOCK_CARD_RESPONSE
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


def test_none_tax_id_should_raise_was_not_possible_retrieve_cards():
    """
    Test raise retrieve cards
    """
    tax_id = None
    card_interface = CardService()

    with pytest.raises(RetrieveCardFailedException):
        card_interface.get_customer_cards_by_tax_id(tax_id)


def test_invalid_tax_id_should_raise_was_not_possible_retrieve_cards():
    """
    Test invalid tax id
    """
    tax_id = "invalid_tax_id_123"
    card_interface = CardService()

    with pytest.raises(RetrieveCardFailedException):
        card_interface.get_customer_cards_by_tax_id(tax_id)


@patch.object(CardService, 'complexity_general_request')
@patch.object(WhiteListService, 'tax_id_in_whitelist')
def test_tax_id_in_whitelist_should_return_a_list_of_cards(whitelist_mock, request_mock):  # pylint: disable=W0621
    """
    Test if tax id is in whitelist
    """
    request_mock.return_value = MOCK_CARD_RESPONSE
    whitelist_mock.return_value = True

    tax_id = "42623529515"
    card_interface = CardService()

    customer_cards = card_interface.get_customer_cards_by_tax_id(tax_id)

    assert customer_cards == MOCK_CARD_RESPONSE


@patch.object(WhiteListService, 'tax_id_in_whitelist')
def test_tax_id_not_in_whitelist_should_return_empty_response(whitelist_mock):  # pylint: disable=W0621
    """
    Test if tax id is in whitelist
    """
    whitelist_mock.return_value = False

    tax_id = "42623529515"
    card_interface = CardService()
    customer_cards = card_interface.get_customer_cards_by_tax_id(tax_id)

    assert customer_cards == []
