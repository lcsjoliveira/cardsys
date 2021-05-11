import unittest

import pytest

from connections.cache import CacheConnection
from exceptions.dmcard import PasswordValidationIsRequired
from services.card_service import CardService


def any_function(*args, **kwargs):  # pylint: disable=unused-argument
    pass


class CardServiceVerifyPasswordTest(unittest.TestCase):  # pylint: disable=too-many-public-methods
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def setUp(self):
        self.mocker.patch.object(CacheConnection, '__init__', any_function)

    def test_verify_password_raises_password_validation_is_required(self):
        self.mocker.patch.object(CacheConnection, 'get_validate_card_password', return_value=None)

        with self.assertRaises(PasswordValidationIsRequired):
            CardService().verify_password(
                account_id='5e31dda992609f001cbfb2a0',
                card_id='1290543:4533547'
            )

    def test_verify_password_raises_password_validation_is_required_false(self):
        self.mocker.patch.object(CacheConnection, 'get_validate_card_password', return_value=False)

        with self.assertRaises(PasswordValidationIsRequired):
            CardService().verify_password(
                account_id='5e31dda992609f001cbfb2a0',
                card_id='1290543:4533547'
            )

    def test_verify_password_successfully(self):
        mock_get_validate_card_password = self.mocker.patch.object(
            CacheConnection, 'get_validate_card_password', return_value=True
        )
        self.mocker.patch.object(CacheConnection, 'delete_validate_card_password', return_value=1)
        verify_password = CardService().verify_password(
            account_id='5e31dda992609f001cbfb2a0',
            card_id='1290543:4533547'
        )
        assert verify_password is None
        mock_get_validate_card_password.assert_called()
