import logging
from typing import List, Dict

import settings
from connections.dmcard_legacy import DMCardLegacyConnection
from parser.dmcard.dmcard_legacy import DMCardLegacyParser

LOGGER = logging.getLogger('sLogger')


class InvoiceLegacyService:

    @staticmethod
    def get_invoices_legacy(card_id: str) -> List[Dict]:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Getting invoices legacy service')
        dm_card_legacy_connection = DMCardLegacyConnection(host=settings.DM_CARD_LEGACY_API_URL)
        associated_code = card_id.split(':')[0]
        invoices_legacy = dm_card_legacy_connection.get_invoices(associated_code=associated_code)
        invoices = DMCardLegacyParser().invoices_parser(invoices=invoices_legacy)
        return DMCardLegacyParser().pdf_link_parser(
            invoices=invoices,
            associated_code=associated_code,
            dm_card_legacy_connection=dm_card_legacy_connection
        )
