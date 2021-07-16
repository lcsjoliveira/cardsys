import unittest

import pytest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError
from utilslib.exceptions.validations import RequiredFieldsError, InvalidFieldValueError

from connections.cache import CacheConnection
from exceptions.card import DoesNotBelongException
from services.card_service import CardService
from utils.system_messages import INVALID_CARD_PASSWORD, VALIDATED_CARD_PASSWORD


def any_function(*args, **kwargs):  # pylint: disable=unused-argument
    pass


class CardServiceValidatePasswordTest(unittest.TestCase):  # pylint: disable=too-many-public-methods
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def setUp(self):
        self.mocker.patch.object(CacheConnection, '__init__', any_function)

    def test_validate_password_raises_required_fields_error(self):
        with self.assertRaises(RequiredFieldsError):
            CardService().validate_password(
                payload={'card_end': '6520'},
                account_id='5e31dda992609f001cbfb2a0',
                card_id='1290543_4533547',
                tax_id='92588517064'
            )

    def test_validate_password_raises_invalid_field_value_error(self):
        with self.assertRaises(InvalidFieldValueError):
            CardService().validate_password(
                payload={'password': '65204'},
                account_id='5e31dda992609f001cbfb2a0',
                card_id='1290543_4533547',
                tax_id='92588517064'
            )

    def test_validate_password_raises_does_not_belong_exception(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '4286275_6519123', 'card': '6048 **** **** 5480'}]
        )

        with self.assertRaises(DoesNotBelongException):
            CardService().validate_password(
                payload={'password': '1234'},
                account_id='5e31dda992609f001cbfb2a0',
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()

    def test_validate_password_invalid_password(self):
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            return_value={'IsValid': False}

        )
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )

        result = CardService().validate_password(
            payload={'password': '123456'},
            account_id='5e31dda992609f001cbfb2a0',
            card_id='1290543_4533547',
            tax_id='92588517064'
        )
        assert result == INVALID_CARD_PASSWORD
        card_mock.assert_called()
        card_list_mock.assert_called()

    def test_validate_password_valid_password(self):
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            return_value={'IsValid': True}

        )
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        redis_mock = self.mocker.patch.object(CacheConnection, 'save_validate_card_password', return_value=None)
        result = CardService().validate_password(
            payload={'password': '123456'},
            account_id='5e31dda992609f001cbfb2a0',
            card_id='1290543_4533547',
            tax_id='92588517064'
        )
        assert result == VALIDATED_CARD_PASSWORD
        card_mock.assert_called()
        card_list_mock.assert_called()
        redis_mock.assert_called()

    def test_validate_password_raises_request_error(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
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
            CardService().validate_password(
                payload={'password': '1234'},
                account_id='5e31dda992609f001cbfb2a0',
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()
        card_mock.assert_called()

    def test_validate_password_raises_request_error_message(self):
        card_list_mock = self.mocker.patch.object(
            CardService,
            'get_customer_cards_by_tax_id',
            return_value=[{'id': '1290543_4533547', 'card': '6048 **** **** 5480'}]
        )
        card_mock = self.mocker.patch.object(
            Requests,
            'post',
            return_value={'Message': 'Cartão inválido! Entre em contato com o SAC.'}
        )

        with self.assertRaises(RequestError):
            CardService().validate_password(
                payload={'password': '1234'},
                account_id='5e31dda992609f001cbfb2a0',
                card_id='1290543_4533547',
                tax_id='92588517064'
            )
        card_list_mock.assert_called()
        card_mock.assert_called()
