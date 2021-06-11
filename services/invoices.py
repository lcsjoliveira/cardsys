import logging
from typing import List, Dict

import settings
from connections.dmcard import DMCardConnection
from exceptions.invoice import CardDoesNotBelongToClient
from parsers.dm_parser import DMCardParser
from parsers.dmcard.dmcard_invoices import DMCardInvoicesParser

LOGGER = logging.getLogger('sLogger')


class InvoicesService:

    def get_invoices(self, card_id: str, tax_id: str) -> List[Dict]:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Getting invoices service')
        card_id = DMCardParser().card_id_to_dmcard(card_id=card_id)
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        cards = dm_card_connection.get_cards(tax_id=tax_id)
        belongs_to_client, card = self.is_tax_id_owner_of_card_invoice(cards=cards, card_id=card_id)
        if not belongs_to_client:
            LOGGER.debug(f'Card id {card_id} does not belong to that client')
            raise CardDoesNotBelongToClient
        invoices = dm_card_connection.get_invoices(card_id=card_id, tax_id=tax_id)
        return DMCardInvoicesParser().invoices_parser(invoices=invoices, card=card)

    @staticmethod
    def is_tax_id_owner_of_card_invoice(cards: list, card_id: str) -> (bool, dict):
        LOGGER.debug('Checking if card belongs to client')
        for card in cards:
            if DMCardParser().card_id_to_dmcard(card_id=card.get('id')) == card_id:
                LOGGER.debug('Card belongs to client')
                return True, card
        LOGGER.debug('Card does not belong to client')
        return False, None
