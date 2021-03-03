import logging

from utilslib.base_request import ServerException
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

LOGGER = logging.getLogger('sLogger')


class DMCardConnection(Requests):
    host = None

    def __init__(self, host: str) -> None:
        self.host = host

    def update_card_invoice_expiration_date(self, card_id: str, expiration_day: str) -> dict:
        try:
            LOGGER.debug('Change invoice expire on DMCard')

            account_id = card_id.split(':')[0]
            url = f'{self.host}/cartoes/{account_id}/vencimentos'
            data = {
                "DiaVencimento": int(expiration_day)
            }

            return self.put(
                url=url,
                json=data
            )

        except RequestError as error:
            LOGGER.debug(
                f"Request Error, status_code: {error.code}, body: {error.body}")
            raise error

        except ServerException as error:
            LOGGER.debug("Change invoice expire endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error getting loan simulation")
            raise ServerException from error
