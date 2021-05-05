import unittest
import pytest

from utilslib.connections.redis import Redis
from utilslib.exceptions.database import RedisConnectionError

from connections.cache import CacheConnection


def any_function(*args, **kwargs):  # pylint: disable=unused-argument
    pass


class RedisConnectionTest(unittest.TestCase):  # pylint: disable=too-many-public-methods
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def setUp(self):
        self.mocker.patch.object(CacheConnection, '__init__', any_function)

    def test_save_validate_card_password_raises_redis_exception(self):
        self.mocker.patch.object(Redis, 'set_item', side_effect=Exception)

        redis_connection = CacheConnection()

        with self.assertRaises(RedisConnectionError):
            redis_connection.save_validate_card_password(
                card_id='1290543:4533547',
                account_id='5e31dda992609f001cbfb2a0',
                validate_password=True
            )

    def test_get_validate_card_password_raises_redis_exception(self):
        self.mocker.patch.object(Redis, 'get_item', side_effect=Exception)

        redis_connection = CacheConnection()

        with self.assertRaises(RedisConnectionError):
            redis_connection.get_validate_card_password(
                card_id='1290543:4533547',
                account_id='5e31dda992609f001cbfb2a0'
            )

    def test_delete_validate_card_password_raises_redis_exception(self):
        self.mocker.patch.object(Redis, 'delete_item', side_effect=Exception)

        redis_connection = CacheConnection()

        with self.assertRaises(RedisConnectionError):
            redis_connection.get_validate_card_password(
                card_id='1290543:4533547',
                account_id='5e31dda992609f001cbfb2a0'
            )
