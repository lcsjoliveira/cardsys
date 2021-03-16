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
            LOGGER.debug(f'Invoices at DMCardLegacy')
            response = self.post(
                url=f'{self.host}/Faturas/GetFaturas',
                json={
                    'codAssociado': associated_code
                },
                headers={
                    'api-version': '6'
                }
            )
            if response[0].get('Vencimento') or response[0].get('MovimentosFatura'):
                LOGGER.debug('Invoices at DMCardLegacy successfully')
                return response
            LOGGER.error(f'Error at DMCardLegacy invoices: {response}')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCardLegacy invoices endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCardLegacy invoices endpoint")
            raise ServerException from error

    def get_pdf_link(self, associated_code: str, invoice_code: int) -> str:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug(f'PDF link at DMCardLegacy')
            response = self.post(
                url=f'{self.host}/Faturas/GetLinkFaturas',
                format_response=False,
                json={
                    'codAssociado': associated_code,
                    'tipo': 1,
                    'CodOperadora': 14,
                    'CodFatura': invoice_code
                },
                headers={
                    'api-version': '5'
                }
            )
            if response.status_code == 200:
                LOGGER.debug('PDF link at DMCardLegacy successfully')
                return response.text
            LOGGER.error(f'Error at DMCardLegacy PDF link: {response}')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCardLegacy PDF link endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCardLegacy PDF link endpoint")
            raise ServerException from error
