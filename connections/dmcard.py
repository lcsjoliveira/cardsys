import json
import logging
from typing import List, Dict

from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import (
    RequestError,
    ServerException
)

import settings
from exceptions.dmcard import RecentlyChangedDueDate, NotPossibleChangeDueDate
from parsers.dmcard.error import ErrorMessage

STATUS_CODE_OK = 200
LOGGER = logging.getLogger('sLogger')
RESULT_DESCRIPTION_START = 'Parabéns! O aumento de limite do seu cartão foi aprovado e você recebeu um acréscimo de R$'
EXPIRATION_DAY_DESCRIPTION = 'Seu vencimento já foi alterado recentemente. Você poderá alterar novamente a partir do ' \
                             'dia '
OVERDUE_INVOICE_FOR_THE_MEMBER = 'Não é possível alterar a data de vencimento ' \
    'pois existe uma fatura em atraso para este associado.'
GET_DETAILS_KEYS = {'always_bill_by_email', 'bill_by_email_active', 'blocked_password'}


class DMCardConnection(Requests):  # pylint: disable=R0904
    host = None

    def __init__(self, host: str) -> None:
        self.host = host

    def get_cards(self, tax_id: str) -> list:
        """
        Exceptions:
            utilslib.exceptions.server.RequestError: raise if request went wrong
            utilslib.exceptions.server.ServerException: raise if endpoint is off or not known error happened
        """
        LOGGER.debug('Get cards')

        try:
            response = self.get(
                url=f'{self.host}/associados/{tax_id}/cartoes'
            )

            return response

        except RequestError as error:
            if error.code == 404 and not error.body:
                LOGGER.debug('Membership without credit card')
                return []
            LOGGER.debug(
                f"Request Error, status_code: {error.code}, body: {error.body}")
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard card list endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error getting card list")
            raise ServerException from error

    def update_card_invoice_expiration_date(self, card_id: str, expiration_day: str, tax_id: str) -> dict:
        try:
            LOGGER.debug('Change invoice expire on DMCard')

            url = f'{self.host}/associados/{tax_id}/cartoes/{card_id}/vencimento'
            data = str(expiration_day)

            response = self.put(
                url=url,
                json=data
            )
            if isinstance(response, dict) and not response.get('descricao'):
                return response
            elif response.get('descricao') and response.get('descricao').startswith(EXPIRATION_DAY_DESCRIPTION):
                message = response.get('descricao')
                messages, data = ErrorMessage().cannot_change_expire_invoice_due_recent_changes(
                    message={"Message": message}
                )
                raise RecentlyChangedDueDate(
                    messages=messages,
                    data=data
                )
            elif response.get('descricao') and response.get('descricao').startswith(OVERDUE_INVOICE_FOR_THE_MEMBER):
                message = response.get('descricao')
                messages, data = ErrorMessage().could_not_change_due_date(
                    message={"Message": message}
                )
                raise NotPossibleChangeDueDate(
                    messages=messages,
                    data=data
                )

            LOGGER.debug('Unexpected response from DMCard update card invoice expiration')
            raise RequestError(code=200, body=response)

        except RecentlyChangedDueDate as error:
            LOGGER.debug("Error because recent changes was made in card invoice expire")
            raise error

        except NotPossibleChangeDueDate as error:
            LOGGER.debug("Error when trying to change date due to delay overdue invoice ")
            raise error

        except RequestError as error:
            LOGGER.debug(f"Request Error, status_code: {error.code}, body: {error.body}")
            raise error

        except ServerException as error:
            LOGGER.debug("Change invoice expire endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error changing invoice expire")
            raise ServerException from error

    def block_card(self, tax_id: str, card_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Blocking card at DMCard')
            self.put(
                url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/bloquear',
                format_response=False
            )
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

    def unblock_card(self, tax_id: str, card_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Unblocking card at DMCard')
            self.put(
                url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/desbloquear',
                format_response=False
            )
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

    def get_cvc(self, card_id: str, tax_id: str) -> dict:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('CVC card at DMCard')
            response = self.get(url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/cvcdinamico')
            if response.get('CVC'):
                LOGGER.debug('CVC card successfully')
                return response
            LOGGER.error(f'Error at DMCard CVC: {response}')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard cvc card endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard cvc card endpoint")
            raise ServerException from error

    def get_invoice_expirations(self, card_id: str, tax_id: str) -> List[dict]:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Invoice expiration day at DMCard')
            response = self.get(url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/vencimento')
            LOGGER.debug('Invoice expiration day successfully')
            return response

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard invoice expiration day endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard invoice expiration day endpoint")
            raise ServerException from error

    def update_card_password(self, payload: dict, card_id: str, tax_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Updating card password')
            self.put(
                url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/senha',
                json=payload,
                format_response=False
            )

            return True

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard change password endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard change password endpoint")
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

    def get_card_contact(self, card_id: str, tax_id: str) -> dict:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Card contact at DMCard Api proxy')
            response = self.get(url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/contato')
            if 'phone' in response.keys() and 'email' in response.keys():
                LOGGER.debug('Card contact successfully')
                return response

            LOGGER.error(f'Error at DMCard Api proxy card contact: {response}')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard Api proxy card contact endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard Api proxy card contact endpoint")
            raise ServerException from error

    def get_invoices(self, card_id: str, tax_id: str) -> List[Dict]:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Invoices at DMCard Api proxy')
            response = self.get(
                url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/ultimasfaturas',
            )

            if response and (response[0].get('vencimento') or response[0].get('lancamentos')):
                LOGGER.debug('Invoices at DMCard Api proxy successfully')
                LOGGER.debug(response)
                return response
            LOGGER.error('Unexpected response from DMCard Api proxy invoices')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard Api proxy invoices endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unknown error on DMCard Api proxy invoices endpoint")
            raise ServerException from error

    def temporary_password(self, payload: dict, card_id: str, tax_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Card temporary password')
            response = self.get(
                url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/contrasenha',
                json=payload,
                format_response=False
            )
            response_body = json.loads(response.text)
            if response.status_code == STATUS_CODE_OK:
                LOGGER.debug('Temporary password at DMCard Api proxy successfully')
                return response_body.get('status')
            LOGGER.error('Unexpected response from DMCard Api proxy temporary password')
            raise RequestError(code=response.status_code, body=response_body)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard temporary password endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard temporary password endpoint")
            raise ServerException from error

    def increase_limit(self, card_id: str, tax_id: str) -> dict:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Card increase limit')
            response = self.put(
                url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/aumentarlimite',
            )
            if response.get('ResultStatus') and response.get('ResultDescription').startswith(RESULT_DESCRIPTION_START):
                return response
            LOGGER.debug('Unexpected response from DMCard Api proxy increase limit')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard card increase limit endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard card increase limit endpoint")
            raise ServerException from error

    def validate_password(self, payload: dict, card_id: str, tax_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            response = self.post(
                url=f'{settings.DM_CARD_PROXY_API_5_URL}/associados/{tax_id}/cartoes/{card_id}/validarsenha',
                json=payload
            )
            if response.get('IsValid') is True or response.get('IsValid') is False:
                LOGGER.debug('Validate password at DMCard Api proxy successfully')
                return response.get('IsValid')

            LOGGER.debug('Unexpected response from DMCard Api proxy validate password')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard Api proxy validate password endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard Api proxy validate password endpoint")
            raise ServerException from error

    def unblock_permanent(self, payload: dict, card_id: str, tax_id: str) -> str:
        """
                Exceptions:
                    - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                    - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
                """
        try:
            LOGGER.debug('Permanent unblock card')
            response = self.post(
                url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/desbloquearcartao',
                json=payload
            )
            if isinstance(response, dict) and response.get('Sucesso') is True:
                LOGGER.debug('Permanent unblock card at DMCard Api proxy successfully')
                return response.get('NumeroCartao', '')[-4:]

            LOGGER.debug('Unexpected response from DMCard Api proxy permanent unblock card')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard Api proxy permanent unblock card endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard Api proxy permanent unblock card endpoint")
            raise ServerException from error

    def unblock_token(self, payload: dict, card_id: str, tax_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Unblock token card')
            response = self.post(
                url=f'{self.host}/associados/{tax_id}/cartoes/{card_id}/obtertokendesbloqueio',
                json=payload
            )
            if isinstance(response, dict) and response.get('Sucesso') is True:
                LOGGER.debug('Unblock token card at DMCard Api proxy successfully')
                return response

            LOGGER.debug('Unexpected response from DMCard Api proxy unblock token card')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard Api proxy unblock token card endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard Api proxy unblock token card endpoint")
            raise ServerException from error

    def get_details(self, card_id: str, tax_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug('Getting details card')
            response = self.get(
                url=f'{settings.DM_CARD_PROXY_API_3_URL}/associados/{tax_id}/cartoes/{card_id}/ecofatura'
            )
            if isinstance(response, dict) and response.keys() == GET_DETAILS_KEYS:
                LOGGER.debug('Get details card at DMCard Api proxy successfully')
                return response

            LOGGER.debug('Unexpected response from DMCard Api proxy to get details card')
            raise RequestError(code=200, body=response)

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard Api proxy get details card endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard Api proxy get details card endpoint")
            raise ServerException from error

    def subscribe_ecoinvoice(self, tax_id: str, card_id: str, payload: dict) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug(f'Subscribing card {card_id} to ecoinvoice')

            self.put(
                url=f'{settings.DM_CARD_PROXY_API_3_URL}/associados/{tax_id}/cartoes/{card_id}/aderirecofatura',
                json=payload,
                format_response=False
            )

            return True

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard Api proxy to subscribe ecoinvoice endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard Api proxy subscribe ecoinvoice endpoint")
            raise ServerException from error

    def update_email(self, tax_id: str, card_id: str, email: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        try:
            LOGGER.debug(f'Updatting card {card_id} email')

            self.put(
                url=f'{settings.DM_CARD_PROXY_API_3_URL}/associados/{tax_id}/cartoes/{card_id}/alteraremail',
                json={
                    "Email": email
                }
            )

            return True

        except RequestError as error:
            raise error

        except ServerException as error:
            LOGGER.debug("DMCard Api proxy to update ecoinvoice email endpoint is off")
            raise error

        except Exception as error:
            LOGGER.critical("Unkown error on DMCard Api proxy update ecoinvoice email endpoint")
            raise ServerException from error
