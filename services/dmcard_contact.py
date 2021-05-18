import logging

import settings
from connections.dmcard import DMCardConnection
from exceptions.card import DoesNotBelongException
from parsers.dm_parser import DMCardParser
from parsers.dmcard.dmcard_contact import DMCardContactParser
from services.card_service import CardService

LOGGER = logging.getLogger('sLogger')


class DMCardContactService:

    @staticmethod
    def get_card_contact(card_id: str, tax_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Getting card contact service')
        card_list = CardService().get_customer_cards_by_tax_id(tax_id=tax_id)
        set_card_ids = {card.get('id') for card in card_list}
        if card_id not in set_card_ids:
            raise DoesNotBelongException

        card_id = DMCardParser().card_id_to_dmcard(card_id=card_id)
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        associated = dm_card_connection.get_card_contact(card_id=card_id, tax_id=tax_id)
        return DMCardContactParser().card_contact(associated=associated)
