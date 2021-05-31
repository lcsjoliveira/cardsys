import unittest

import pytest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError
from utilslib.exceptions.validations import RequiredFieldsError, InvalidFieldValueError

from connections.cache import CacheConnection
from exceptions.card import DoesNotBelongException
from services.card_service import CardService
from tests.fixtures.unblock_token_fixture import RESPONSE


def any_function(*args, **kwargs):  # pylint: disable=unused-argument
    pass


class CardServiceUnblockTokenTest(unittest.TestCase):  # pylint: disable=too-many-public-methods
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def setUp(self):
        self.mocker.patch.object(CacheConnection, '__init__', any_function)

    def test_unblock_token_raises_required_fields_error(self):
        with self.assertRaises(RequiredFieldsError):
            CardService().unblock_token(
                payload={'title': 'Foreclosure of a Dream'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )

    def test_unblock_token_raises_invalid_field_value_error(self):
        with self.assertRaises(InvalidFieldValueError):
            CardService().unblock_token(
                payload={'card_end': '12345', 'expiration_date': '17/03'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )

    def test_unblock_token_raises_does_not_belong_exception(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '4286275_6519123', 'card': '6048 **** **** 5480'}]
        )

        with self.assertRaises(DoesNotBelongException):
            CardService().unblock_token(
                payload={'card_end': '1234', 'expiration_date': '17/03'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()

    def test_unblock_token_raises_request_error(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 1234'}]
        )
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            side_effect=RequestError(
                code='400',
                body=''
            )
        )

        with self.assertRaises(RequestError):
            CardService().unblock_token(
                payload={'card_end': '1234', 'expiration_date': '17/03'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()
        card_mock.assert_called()

    def test_unblock_token_raises_request_error_message(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 1234'}]
        )
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            return_value={'Sucesso': False}
        )

        with self.assertRaises(RequestError):
            CardService().unblock_token(
                payload={'card_end': '1234', 'expiration_date': '17/03'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()
        card_mock.assert_called()

    def test_unblock_token_successfully(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 1234'}]
        )
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            return_value=RESPONSE
        )
        redis_mock = self.mocker.patch.object(CacheConnection, 'save_unblock_permanent', return_value=None)

        result = CardService().unblock_token(
            payload={'card_end': '1234', 'expiration_date': '17/03'},
            card_id='1290543_4533547',
            tax_id='92588517064'
        )
        assert result == {'cellphone': '***45900'}
        card_list_mock.assert_called()
        card_mock.assert_called()
        redis_mock.assert_called()
