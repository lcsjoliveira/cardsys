import unittest

import pytest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError
from utilslib.exceptions.validations import RequiredFieldsError, InvalidFieldValueError

from connections.cache import CacheConnection
from exceptions.card import DoesNotBelongException, TokenSmsExpiredException
from services.card_service import CardService


def any_function(*args, **kwargs):  # pylint: disable=unused-argument
    pass


class CardServiceUnblockPermanentTest(unittest.TestCase):  # pylint: disable=too-many-public-methods
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def setUp(self):
        self.mocker.patch.object(CacheConnection, '__init__', any_function)

    def test_unblock_permanent_raises_required_fields_error(self):
        with self.assertRaises(RequiredFieldsError):
            CardService().unblock_permanent(
                payload={'title': 'Deseando Destruir y Matar - V8'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )

    def test_unblock_permanent_raises_invalid_field_value_error(self):
        with self.assertRaises(InvalidFieldValueError):
            CardService().unblock_permanent(
                payload={'token': '65204'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )

    def test_unblock_permanent_raises_does_not_belong_exception(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '4286275_6519123', 'card': '6048 **** **** 5480'}]
        )

        with self.assertRaises(DoesNotBelongException):
            CardService().unblock_permanent(
                payload={'token': '1234'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()

    def test_unblock_permanent_raises_token_sms_expired_exception(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '4286275_6519123', 'card': '6048 **** **** 5480'}]
        )
        card_cache_mock = self.mocker.patch.object(
            CacheConnection,
            'get_unblock_permanent',
            return_value=None
        )

        with self.assertRaises(TokenSmsExpiredException):
            CardService().unblock_permanent(
                payload={'token': '1234'},
                card_id='4286275_6519123',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()
        card_cache_mock.assert_called()

    def test_unblock_permanent_raises_request_error(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        card_cache_mock = self.mocker.patch.object(
            CacheConnection,
            'get_unblock_permanent',
            return_value={'card_number': '6048910432425989', 'validity': '1024'}
        )
        redis_mock = self.mocker.patch.object(CacheConnection, 'delete_unblock_permanent', return_value=None)
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            side_effect=RequestError(
                code='400',
                body=''
            )
        )

        with self.assertRaises(RequestError):
            CardService().unblock_permanent(
                payload={'token': '1234'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()
        card_cache_mock.assert_called()
        redis_mock.assert_called()
        card_mock.assert_called()

    def test_unblock_permanent_raises_request_error_message(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        card_cache_mock = self.mocker.patch.object(
            CacheConnection,
            'get_unblock_permanent',
            return_value={'card_number': '6048910432425989', 'validity': '1024'}
        )
        redis_mock = self.mocker.patch.object(CacheConnection, 'delete_unblock_permanent', return_value=None)
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            return_value={'Sucesso': False}
        )

        with self.assertRaises(RequestError):
            CardService().unblock_permanent(
                payload={'token': '1234'},
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()
        card_cache_mock.assert_called()
        redis_mock.assert_called()
        card_mock.assert_called()

    def test_unblock_permanent_successfully(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[
                {'id': '1290543_4533547', 'card': '6048 **** **** 5480'},
                {'id': 'any_id', 'card': '2469 **** **** 5989'}]
        )
        card_cache_mock = self.mocker.patch.object(
            CacheConnection,
            'get_unblock_permanent',
            return_value={'card_number': '6048910432425989', 'validity': '1024'}
        )
        redis_mock = self.mocker.patch.object(CacheConnection, 'delete_unblock_permanent', return_value=None)
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            return_value={'Sucesso': True, 'NumeroCartao': '6048910432425989'}
        )

        result = CardService().unblock_permanent(
            payload={'token': '1234'},
            card_id='1290543_4533547',
            tax_id='92588517064'
        )
        assert result == {'id': 'any_id', 'card': '2469 **** **** 5989'}
        assert card_list_mock.call_count == 2
        card_cache_mock.assert_called()
        redis_mock.assert_called()
        card_mock.assert_called()
