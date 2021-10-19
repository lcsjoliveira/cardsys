"""Module representation to external card service"""

from datetime import time, datetime, timedelta

import settings
from connections.cache import CacheConnection
from connections.dmcard import DMCardConnection
from exceptions.card import DoesNotBelongException, TokenSmsExpiredException
from exceptions.dmcard import (
    RetrieveCardFailedException,
    ChangePeriodNotAllowed,
    IncreasePeriodNotAllowed,
    PasswordValidationIsRequired
)
from parsers.card import CardParser
from parsers.dm_parser import DMCardParser as DMParser
from parsers.dmcard.dmcard import DMCardParser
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
        LOGGER.debug('Getting customer cards by tax_id')
        if not isinstance(tax_id, str) or not str.isdigit(tax_id):
            raise RetrieveCardFailedException

        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        response = dmcard_connection.get_cards(tax_id=tax_id)

        return CardParser().cards_list(
            card_list=response
        )

    def update_card_password(self, payload: dict, card_id: str, tax_id: str) -> bool:
        """
        Exceptions:
            - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
            - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Updating the card password')
        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        card_end = ''
        update_card = {}
        for card in card_list:
            if card_id == card.get('id'):
                card_end = card.get('card')[-4:]
                update_card = card
        if not card_end:
            raise DoesNotBelongException

        if card_end == '****':
            LOGGER.debug(f"card list debug - {card_list}")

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
        LOGGER.debug('Getting temporary password')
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
        LOGGER.debug('Validating card password')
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
        LOGGER.debug('Verify password')
        card_id = card_id.replace('_', ':')
        cache_connection = CacheConnection()
        value = cache_connection.get_validate_card_password(account_id=account_id, card_id=card_id)
        if value is True:
            cache_connection.delete_validate_card_password(account_id=account_id, card_id=card_id)
            return
        raise PasswordValidationIsRequired

    def unblock_permanent(self, payload: dict, card_id: str, tax_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
                - utilslib.exceptions.validations.RequiredFieldsError: Raises when some field is missing
                - utilslib.exceptions.validations.InvalidFieldValueError: Raises when some field value is invalid
                - utilslib.exceptions.database.RedisConnectionError: Raises when unable to connect on redis
                - DoesNotBelongException: Raised when card does not belong to the user
                - TokenSmsExpiredException: Raised when the information after ten minutes is no longer available
        """
        PayloadValidation().payload_unblock_permanent(data=payload)

        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        set_card_ids = {card.get('id') for card in card_list}
        if card_id not in set_card_ids:
            raise DoesNotBelongException

        cache_connection = CacheConnection()
        unblock_values = cache_connection.get_unblock_permanent(card_id=card_id)
        if not unblock_values:
            raise TokenSmsExpiredException

        cache_connection.delete_unblock_permanent(card_id=card_id)
        unblock_permanent_payload = DMCardParser().unblock_permanent_payload(
            payload=payload,
            unblock_values=unblock_values
        )
        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        definitive_card_last_numbers = dmcard_connection.unblock_permanent(
            payload=unblock_permanent_payload,
            card_id=DMParser().card_id_to_dmcard(card_id=card_id),
            tax_id=tax_id
        )

        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        unblock_card = {}
        for card in card_list:
            if definitive_card_last_numbers == card.get('card')[-4:]:
                unblock_card = card
        return unblock_card

    def unblock_token(self, payload: dict, card_id: str, tax_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
                - utilslib.exceptions.validations.RequiredFieldsError: Raises when some field is missing
                - utilslib.exceptions.validations.InvalidFieldValueError: Raises when some field value is invalid
                - utilslib.exceptions.database.RedisConnectionError: Raises when unable to connect on redis
                - DoesNotBelongException: Raised when card does not belong to the user
        """
        PayloadValidation().payload_unblock_token(data=payload)

        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        set_card_ids = {card.get('id') for card in card_list}
        if card_id not in set_card_ids:
            raise DoesNotBelongException

        unblock_token_payload = DMCardParser().unblock_token_payload(payload=payload)
        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        response = dmcard_connection.unblock_token(
            payload=unblock_token_payload,
            card_id=DMParser().card_id_to_dmcard(card_id=card_id),
            tax_id=tax_id
        )

        unblock_permanent_cache_payload = DMCardParser().unblock_permanent_cache_payload(
            payload=payload,
            response=response
        )
        CacheConnection().save_unblock_permanent(card_id=card_id, unblock_permanent=unblock_permanent_cache_payload)

        data = DMCardParser().extract_cellphone(response=response)

        return data

    def get_details(self, card_id: str, tax_id: str) -> dict:
        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        set_card_ids = {card.get('id') for card in card_list}
        if card_id not in set_card_ids:
            raise DoesNotBelongException

        contact = DMCardContactService().get_card_contact(card_id=card_id, tax_id=tax_id)

        card_id = DMParser().card_id_to_dmcard(card_id=card_id)
        #dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        # response = dmcard_connection.get_details(
        #    card_id=card_id,
        #    tax_id=tax_id
        # )
        response = {
            'always_bill_by_email': True,
            'bill_by_email_active': True,
            'blocked_password': False
        }
        return CardParser().get_details(response=response, contact=contact)

    def update_email(self, card_id: str, tax_id: str, email: str) -> dict:
        PayloadValidation.check_email(email=str(email))
        card_list = self.get_customer_cards_by_tax_id(tax_id=tax_id)
        card_ids = {card.get('id') for card in card_list}
        if card_id not in card_ids:
            raise DoesNotBelongException

        card_id = DMParser().card_id_to_dmcard(card_id=card_id)

        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)

        dmcard_connection.update_email(
            card_id=card_id,
            tax_id=tax_id,
            email=email,
        )
