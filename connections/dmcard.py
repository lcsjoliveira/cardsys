import logging
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import (
    RequestError,
    ServerException
)

from exceptions.card import DMCardCVCException

LOGGER = logging.getLogger('sLogger')


class DMCardConnection(Requests):
    def __init__(self, host: str):
        self.host = host

    def block_card(self, card_id: str) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Blocking card at DMCard')
            self.post(url=f'{self.host}/Contas/{card_id}/Bloqueio')
            LOGGER.debug('Card blocking successfully')
            return True

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard block card endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard block card endpoint")
            raise ServerException from error

    def unblock_card(self, card_id: str) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Unblocking card at DMCard')
            self.delete(url=f'{self.host}/Contas/{card_id}/Bloqueio')
            LOGGER.debug('Card unblocking successfully')
            return True

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard unblock card endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard unblock card endpoint")
            raise ServerException from error

    def cvc_card(self, card_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('CVC card at DMCard')
            response = self.post(url=f'{self.host}/cartoes/{card_id}/DCVCs')
            if response.get('Valor') and response.get('JanelaDeTempo') and response.get('TempoRestante'):
                LOGGER.debug('CVC card successfully')
                return response
            LOGGER.error(f'Error at DMCard CVC: {response}')
            raise DMCardCVCException

        except (DMCardCVCException, RequestError) as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard cvc card endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard cvc card endpoint")
            raise ServerException from error
