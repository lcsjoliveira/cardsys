import logging
from typing import List

import settings
from connections.dmcard import DMCardConnection
from parsers.dm_parser import DMCardParser

LOGGER = logging.getLogger('sLogger')


class InvoiceExpirationService:

    @staticmethod
    def invoice_expiration_day(card_id: str, tax_id: str) -> List[dict]:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Invoice expiration day service')
        dm_card_parser = DMCardParser()
        card_id = dm_card_parser.card_id_to_dmcard(card_id)

        dm_card_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        invoice_expirations = dm_card_connection.get_invoice_expirations(card_id=card_id, tax_id=tax_id)
        return DMCardParser().invoice_expiration_day(invoice_expirations=invoice_expirations)
