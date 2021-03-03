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
            LOGGER.critical("Unkown error changing invoice expire")
            raise ServerException from error

    def get_customer_cards_by_tax_id(self, tax_id: str) -> dict:
        try:
            LOGGER.debug('Get customer cards on DMCard')
            url = f'{self.host}/associados/{tax_id}/cartoes'

            return self.get(
                url=url
            )

        except RequestError as error:
            LOGGER.debug(
                f"Request Error, status_code: {error.code}, body: {error.body}")
            raise error

        except ServerException as error:
            LOGGER.debug("Get customer cards endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error getting customer cards")
            raise ServerException from error

    def get_card_transactions(self, tax_id: str, card_id: str, year_and_month: str) -> dict:
        try:
            LOGGER.debug('Get card transactions on DMCard')
            url = f'{self.host}/associados/{tax_id}/cartoes/{card_id}/fatura?data={year_and_month}'

            return self.get(
                url=url
            )

        except RequestError as error:
            LOGGER.debug(
                f"Request Error, status_code: {error.code}, body: {error.body}")
            raise error

        except ServerException as error:
            LOGGER.debug("Get card transactions endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error getting card transactions")
            raise ServerException from error
