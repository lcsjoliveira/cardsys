"""Module representation to external card service"""
from utilslib.base_request import External
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

import settings
from exceptions.dmcard import RetrieveCardFailedException, InvalidCardNumberException, ChangeInvoiceExpireException
from services.api.whitelist_service import WhiteListService


class CardService(External, Requests):
    """Class service to external card service"""

    def get_customer_cards_by_tax_id(self, tax_id: str) -> list:
        """try to get customer's cards

        Arguments:
            tax_id {str} -- customer tax id to retr

        Raises:
            RetrieveCardFailedException: raise if external call fails or tax_id retrieved from token is invalid

        Returns:
            list -- list of cards
        """

        try:
            if not isinstance(tax_id, str) or not str.isdigit(tax_id):
                raise RetrieveCardFailedException

            whitelist_service = WhiteListService()
            tax_id_in_whitelist = whitelist_service.tax_id_in_whitelist(tax_id)

            if not tax_id_in_whitelist:
                return []

            response = self.complexity_general_request(
                link_target=f'{settings.DM_CARD_API_URL}/associados/{tax_id}/cartoes',
                http_verb='get'
            )

            return response
        except Exception:
            raise RetrieveCardFailedException

    def get_card_transactions(self, tax_id, card_id: str, year_and_month: str) -> list:
        """try to get customer's card transactions

        Arguments:
            tax_id {str} -- customer tax id
            card_id {str} -- customer card id
            year_and_month {str} -- date YYYYMM to make search

        Raises:
            RetrieveCardFailedException: raise if external call fails or tax_id retrieved from token is invalid
            InvalidCardNumberException: raise if a card id with more digits or with letters is informed
        Returns:
            list -- list of transactions
        """

        try:
            if (not card_id.isdigit()) or (len(card_id) != 4):
                raise InvalidCardNumberException()

            dm_card_api_url = settings.DM_CARD_API_URL
            link_target = f'{dm_card_api_url}/associados/{tax_id}/cartoes/{card_id}/fatura?data={year_and_month}'
            response = self.complexity_general_request(
                link_target=link_target,
                http_verb='get'
            )

            transactions = response.get('lancamentos')

            parsed_response = []

            for transaction in transactions:
                transaction_date = transaction.get("dataLancamento")
                if transaction_date == 'NULL':
                    continue

                parsed_response.append({
                    "type": transaction.get("tipoLancamento").lower(),
                    "description": transaction.get("descricao"),
                    "value": transaction.get("valor"),
                    "invoice_code": transaction.get("codigoFatura"),
                    "date": transaction_date
                })

            return parsed_response
        except InvalidCardNumberException:
            raise InvalidCardNumberException
        except Exception:
            raise RetrieveCardFailedException

    def update_card_invoice_expiration_date(self, card_id: str, expiration_day: str) -> dict:
        try:
            if (not card_id.isdigit()) or (len(card_id) != 4):
                raise InvalidCardNumberException()

            account_id = card_id.split(':')[0]
            url = f'{settings.DM_CARD_API_URL}/cartoes/{account_id}/vencimentos'
            data = {
                "DiaVencimento": int(expiration_day)
            }

            response = self.put(
                url=url,
                json=data
            )

            return {
                "invoice_expiration": response.get('DiaVencimento')
            }

        except InvalidCardNumberException:
            raise InvalidCardNumberException

        except RequestError as error:
            if error.code == 400:
                raise ChangeInvoiceExpireException
            else:
                raise RequestError(error.code, error.body)

        except Exception:
            raise RetrieveCardFailedException
