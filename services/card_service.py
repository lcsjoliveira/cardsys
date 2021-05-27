"""Module representation to external card service"""

from datetime import time, datetime, timedelta

import settings
from connections.cache import CacheConnection
from connections.dmcard import DMCardConnection
from exceptions.card import DoesNotBelongException
from exceptions.dmcard import (
    RetrieveCardFailedException,
    InvalidCardNumberException,
    ChangePeriodNotAllowed,
    IncreasePeriodNotAllowed,
    PasswordValidationIsRequired
)
from parsers.card import CardParser
from parsers.dmcard.dmcard import DMCardParser
from parsers.dm_parser import DMCardParser as DMParser
from services.dmcard_contact import DMCardContactService
from settings import LOGGER
from utils.system_messages import VALIDATED_CARD_PASSWORD, INVALID_CARD_PASSWORD
from validations.payload import PayloadValidation

FORBIDDEN_PERIOD_START_TIME = time(0)
FORBIDDEN_PERIOD_END_TIME = time(6)


class CardService:  # pylint: disable=R0904
    """Class service to external card service"""

    def get_customer_cards_by_tax_id(self, tax_id: str) -> list:
        """
        Raises:
            RetrieveCardFailedException: raise if external call fails or tax_id retrieved from token is invalid
        """
        if not isinstance(tax_id, str) or not str.isdigit(tax_id):
            raise RetrieveCardFailedException

        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        response = dmcard_connection.get_cards(tax_id=tax_id)

        return CardParser().cards_list(
            card_list=response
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

            dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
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

    def update_card_password(self, payload: dict, card_id: str, tax_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        card_end = ''
        update_card = {}
        for card in card_list:
            if card_id == card.get('id'):
                card_end = card.get('card')[-4:]
                update_card = card
        if not card_end:
            raise DoesNotBelongException

        parsed_payload = CardParser().change_password_card(
            payload=payload,
            card_end=card_end
        )

        card_id = DMParser().card_id_to_dmcard(card_id=card_id)

        DMCardConnection(settings.DM_CARD_PROXY_API_URL).update_card_password(
            payload=parsed_payload,
            card_id=card_id,
            tax_id=tax_id
        )

        return update_card

    def update_card_invoice_expiration_date(self, card_id: str, expiration_day: str, tax_id: str) -> dict:
        if self.is_not_allowed_time_to_update_card_invoice_expiration():
            LOGGER.debug('Not allowed time to update card invoice expiration')
            raise ChangePeriodNotAllowed()

        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        set_card_ids = {card.get('id') for card in card_list}
        if card_id not in set_card_ids:
            raise DoesNotBelongException

        card_id = DMParser().card_id_to_dmcard(card_id=card_id)

        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        response = dmcard_connection.update_card_invoice_expiration_date(
            card_id=card_id,
            expiration_day=expiration_day,
            tax_id=tax_id
        )
        return DMCardParser.update_card_invoice_expiration_date_parser(response=response)

    @staticmethod
    def is_not_allowed_time_to_update_card_invoice_expiration():
        LOGGER.debug('Verifying if time to update card invoice expiration are allowed')
        is_not_allowed = True
        now = datetime.utcnow() - timedelta(hours=3)
        if not FORBIDDEN_PERIOD_START_TIME <= now.time() <= FORBIDDEN_PERIOD_END_TIME:
            is_not_allowed = False
        return is_not_allowed

    def temporary_password(self, payload: dict, card_id: str, tax_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        PayloadValidation().payload_temporary_password(data=payload)
        parsed_payload = CardParser().card_temporary_password(
            payload=payload,
        )
        card_id = DMParser().card_id_to_dmcard(card_id=card_id)
        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        response = dmcard_connection.temporary_password(
            payload=parsed_payload,
            card_id=card_id,
            tax_id=tax_id
        )
        return CardParser().message_card_temporary_password(response=response)

    def increase_limit(self, card_id: str, tax_id: str, check_time) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        if not self.is_enable_to_increase_limit(check_time=check_time):
            LOGGER.debug('Not allowed time to increase limit')
            raise IncreasePeriodNotAllowed()
        card_id = DMParser().card_id_to_dmcard(card_id=card_id)
        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        response = dmcard_connection.increase_limit(
            card_id=card_id,
            tax_id=tax_id
        )
        return CardParser().increase_limit(response=response)

    def is_enable_to_increase_limit(self, check_time, start_time=time(6, 0), end_time=time(23, 0)) -> bool:
        return start_time <= check_time <= end_time

    def validate_password(self, payload: dict, card_id: str, tax_id: str, account_id: str) -> dict:
        PayloadValidation().payload_validate_password(data=payload)
        password = payload.get('password')
        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        card_end = ''
        for card in card_list:
            if card_id == card.get('id'):
                card_end = card.get('card')[-4:]
        if not card_end:
            raise DoesNotBelongException

        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        validate_password_payload = DMCardParser().validate_password_payload(password=password, card_end=card_end)
        response = dmcard_connection.validate_password(
            payload=validate_password_payload,
            card_id=DMParser().card_id_to_dmcard(card_id=card_id),
            tax_id=tax_id
        )
        if response is True:
            CacheConnection().save_validate_card_password(
                card_id=card_id.replace('_', ':'),
                account_id=account_id,
                validate_password=True
            )
            return VALIDATED_CARD_PASSWORD

        return INVALID_CARD_PASSWORD

    def subscribe_card_to_ecoinvoice(self, tax_id: str, card_id: str) -> bool:
        LOGGER.info("subscribing card to ecoinvoice")

        LOGGER.debug("retrieving user email")
        card_id = DMParser().card_id_to_dmcard(card_id=card_id)
        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        contact = dmcard_connection.get_card_contact(
            card_id=card_id,
            tax_id=tax_id
        )

        payload = {
            "Email": contact["email"]
        }

        LOGGER.debug("user email retrieved successfully")
        dmcard_connection.subscribe_ecoinvoice(
            tax_id=tax_id,
            card_id=card_id,
            payload=payload)

        LOGGER.debug(f"card {card_id} subscribed successfully")
        return True

    def verify_password(self, account_id: str, card_id: str) -> None:
        card_id = card_id.replace('_', ':')
        cache_connection = CacheConnection()
        value = cache_connection.get_validate_card_password(account_id=account_id, card_id=card_id)
        if value is True:
            cache_connection.delete_validate_card_password(account_id=account_id, card_id=card_id)
            return
        raise PasswordValidationIsRequired

    def get_details(self, card_id: str, tax_id: str) -> dict:
        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        set_card_ids = {card.get('id') for card in card_list}
        if card_id not in set_card_ids:
            raise DoesNotBelongException

        contact = DMCardContactService().get_card_contact(card_id=card_id, tax_id=tax_id)

        card_id = DMParser().card_id_to_dmcard(card_id=card_id)
        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        response = dmcard_connection.get_details(
            card_id=card_id,
            tax_id=tax_id
        )
        return CardParser().get_details(response=response, contact=contact)
