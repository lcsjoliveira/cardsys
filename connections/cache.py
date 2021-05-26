import json
import logging
import traceback
import settings
from utilslib.connections.redis import Redis
from utilslib.exceptions.database import RedisConnectionError

LOGGER = logging.getLogger("sLogger")


class CacheConnection:
    redis = None

    def __init__(self):
        LOGGER.debug('Connecting on redis')
        self.redis = Redis(settings.REDIS_DB_URL)

    def save_validate_card_password(
            self, card_id: str, account_id: str, validate_password: bool, expires_in=15
    ) -> None:
        """
        Exceptions:
            - utilslib.exceptions.database.RedisConnectionError: Raises when unable to connect on redis
        """
        LOGGER.debug('Saving validate card password info on redis')
        try:
            self.redis.set_item(
                key=f'validate_card_password:{card_id}:{account_id}',
                value=json.dumps(validate_password),
                time_to_expire=expires_in
            )
        except Exception as error:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical("Error connecting on redis database")
            raise RedisConnectionError from error

    def get_validate_card_password(self, card_id: str, account_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.database.RedisConnectionError: Raises when unable to connect on redis
        """
        LOGGER.debug('Getting validate card password info on redis')
        try:
            valid = self.redis.get_item(f'validate_card_password:{card_id}:{account_id}')
            if valid:
                return json.loads(valid)
        except Exception as error:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical("Error connecting on redis database")
            raise RedisConnectionError from error

    def delete_validate_card_password(self, card_id: str, account_id: str):
        """
        Exceptions:
            - utilslib.exceptions.database.RedisConnectionError: Raises when unable to connect on redis
        """
        LOGGER.debug('Delete validate card password info on redis')
        try:
            return self.redis.delete_item(f'validate_card_password:{card_id}:{account_id}')
        except Exception as error:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical("Error connecting on redis database")
            raise RedisConnectionError from error

    def save_unblock_permanent(
            self, card_id: str, unblock_permanent: dict, expires_in=480  # TODO ver un tiempo adecuado con Leonardo
    ) -> None:
        """
        Exceptions:
            - utilslib.exceptions.database.RedisConnectionError: Raises when unable to connect on redis
        """
        LOGGER.debug('Saving unblock permanent info on redis')
        try:
            self.redis.set_item(
                key=f'unblock_permanent:{card_id}',
                value=json.dumps(unblock_permanent),
                time_to_expire=expires_in
            )
        except Exception as error:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical("Error connecting on redis database")
            raise RedisConnectionError from error

    def get_unblock_permanent(self, card_id: str) -> dict:
        """
        Exceptions:
            - utilslib.exceptions.database.RedisConnectionError: Raises when unable to connect on redis
        """
        LOGGER.debug('Getting unblock permanent info on redis')
        try:
            unblock_values = self.redis.get_item(f'unblock_permanent:{card_id}')
            if unblock_values:
                return json.loads(unblock_values)
        except Exception as error:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical("Error connecting on redis database")
            raise RedisConnectionError from error

    def delete_unblock_permanent(self, card_id: str):
        """
        Exceptions:
            - utilslib.exceptions.database.RedisConnectionError: Raises when unable to connect on redis
        """
        LOGGER.debug('Delete unblock permanent info on redis')
        try:
            return self.redis.delete_item(f'unblock_permanent:{card_id}')
        except Exception as error:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical("Error connecting on redis database")
            raise RedisConnectionError from error
