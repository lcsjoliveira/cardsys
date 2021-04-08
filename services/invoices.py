import logging
from typing import List, Dict

import settings
from connections.dmcard import DMCardConnection
from parsers.dmcard.dmcard_invoices import DMCardInvoicesParser
from parsers.dm_parser import DMCardParser

LOGGER = logging.getLogger('sLogger')


class InvoicesService:

    @staticmethod
    def get_invoices(card_id: str, tax_id: str) -> List[Dict]:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Getting invoices service')
        card_id = DMCardParser().card_id_to_dmcard(card_id=card_id)

        dm_card_connection = DMCardConnection(host=settings.DM_CARD_API_URL)
        invoices = dm_card_connection.get_invoices(card_id=card_id, tax_id=tax_id)
        return DMCardInvoicesParser().invoices_parser(invoices=invoices)
