import logging
from typing import List, Dict
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import (
    RequestError,
    ServerException
)

LOGGER = logging.getLogger('sLogger')


class DMCardLegacyConnection(Requests):
    host = None

    def __init__(self, host: str) -> None:
        self.host = host

    def get_invoices(self, associated_code: str) -> List[Dict]:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug(f'Invoices at DMCardLegacy: {associated_code}')
            response = self.post(
                url=f'{self.host}/Faturas/GetFaturas',
                json={
                    'codAssociado': associated_code
                },
                headers={
                    'api-version': '6'
                }
            )
            LOGGER.debug(f'Response: {response[0]}')
            if response[0].get('MovimentosFatura'):
                LOGGER.debug('Invoices at DMCardLegacy')
                return response
            LOGGER.error(f'Error at DMCardLegacy invoices: {response}')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCardLegacy invoices endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical(f"Unkown error on DMCardLegacy invoices endpoint: {response}")
            raise ServerException from error
