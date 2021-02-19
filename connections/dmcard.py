import logging

from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import (
    RequestError,
    ServerException
)

import settings

LOGGER = logging.getLogger('sLogger')


class DmCardConnection(Requests):

    def get_cards(self, tax_id: str) -> list:
        """
        Raises:
            RequestError: raise if request went wrong
            ServerException: raise if endpoint is off or not known error happened
        """
        try:
            response = self.get(
                url=f'{settings.DM_CARD_API_URL}/associados/{tax_id}/cartoes'
            )

            return response
        except RequestError as error:
            LOGGER.debug(
                f"Request Error, status_code: {error.code}, body: {error.body}")
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard loan profiles endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error getting loan profiles")
            raise ServerException from error
