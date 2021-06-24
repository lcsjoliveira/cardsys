import logging
import settings

from utilslib.exceptions.server import (
    RequestError,
    ServerException
)
from connections.dmcard import DMCardConnection
from exceptions.card import DoesNotBelongException, RetrieveCardFailedException
from parsers.dm_parser import DMCardParser
from parsers.card import CardParser
from parsers.dmcard.dmcard_contact import DMCardContactParser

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
        if not isinstance(tax_id, str) or not str.isdigit(tax_id):
            raise RetrieveCardFailedException

        dmcard_connection = DMCardConnection(settings.DM_CARD_PROXY_API_URL)
        response = dmcard_connection.get_cards(tax_id=tax_id)

        card_list = CardParser().cards_list(
            card_list=response
        )
        set_card_ids = {card.get('id') for card in card_list}
        if card_id not in set_card_ids:
            raise DoesNotBelongException

        card_id = DMCardParser().card_id_to_dmcard(card_id=card_id)
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)

        try:
            contact = dm_card_connection.get_card_contact(card_id=card_id, tax_id=tax_id)
        except RequestError:
            LOGGER.debug('No data found for this card')

            contact = {
                'phone': None,
                'email': None
            }

        except ServerException:
            LOGGER.critical('Server error consulting card contact')

            contact = {
                'phone': None,
                'email': None
            }

        return DMCardContactParser().card_contact(data=contact)
