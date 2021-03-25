"""Module representation to external card service"""

from datetime import datetime, time, timedelta

import settings
from settings import LOGGER
from connections.dmcard import DMCardConnection
from exceptions.dmcard import RetrieveCardFailedException, InvalidCardNumberException, ChangePeriodNotAllowed
from parser.dmcard.dmcard import DMCardParser

FORBIDDEN_PERIOD_START_TIME = time(0)
FORBIDDEN_PERIOD_END_TIME = time(6)


class CardService:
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

            dmcard_connection = DMCardConnection(settings.DM_CARD_API_URL)
            response = dmcard_connection.get_customer_cards_by_tax_id(tax_id=tax_id)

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

            dmcard_connection = DMCardConnection(settings.DM_CARD_API_URL)
            response = dmcard_connection.get_card_transactions(
                tax_id=tax_id,
                card_id=card_id,
                year_and_month=year_and_month
            )

            transactions = response.get('lancamentos')

            parsed_response = []

            for transaction in transactions:
                transaction_date = transaction.get("dataLancamento")
                if transaction_date == 'NULL':
                    continue

                parsed_response.append(DMCardParser.transaction_parser(transaction=transaction))

            return parsed_response
        except InvalidCardNumberException:
            raise InvalidCardNumberException
        except Exception:
            raise RetrieveCardFailedException

    def update_card_invoice_expiration_date(self, card_id: str, expiration_day: str) -> dict:
        if self.is_not_allowed_time_to_update_card_invoice_expiration():
            LOGGER.debug('Not allowed time to update card invoice expiration')
            raise ChangePeriodNotAllowed()
        dmcard_connection = DMCardConnection(settings.DM_CARD_API_URL)
        response = dmcard_connection.update_card_invoice_expiration_date(card_id, expiration_day)
        return {
            "invoice_expiration": response.get('DiaVencimento')
        }

    @staticmethod
    def is_not_allowed_time_to_update_card_invoice_expiration():
        LOGGER.debug('Verifying if time to update card invoice expiration are allowed')
        is_not_allowed = True
        now = datetime.utcnow() - timedelta(hours=3)
        if not FORBIDDEN_PERIOD_START_TIME <= now.time() <= FORBIDDEN_PERIOD_END_TIME:
            is_not_allowed = False
        return is_not_allowed
