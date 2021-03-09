"""Module representation to external card service"""
from connections.dmcard import DMCardConnection
from parser.card import CardParser
from utilslib.base_request import External

import settings
from exceptions.card import (
    InvalidCardNumberException,
    RetrieveCardFailedException
)


class CardService(External):
    """Class service to external card service"""

    def get_customer_cards_by_tax_id(self, tax_id: str) -> list:
        """
        Raises:
            RetrieveCardFailedException: raise if external call fails or tax_id retrieved from token is invalid
        """

        card_list = DMCardConnection(host=settings.DM_CARD_API_URL).get_cards(tax_id=tax_id)

        return CardParser().cards_list(
            card_list=card_list
        )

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

            if 'lancamentos' in response:
                transactions = response.get('lancamentos')
            else:
                raise RetrieveCardFailedException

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

    def update_card_password(self, payload: dict, card_id: str, tax_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        parsed_payload = CardParser().change_password_card(
            payload=payload,
        )

        DMCardConnection(settings.DM_CARD_API_URL).update_card_password(
            payload=parsed_payload,
            card_id=card_id,
            tax_id=tax_id
        )

        return True
