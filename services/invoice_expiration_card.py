import logging
from typing import List

import settings
from connections.dmcard import DMCardConnection
from parsers.dmcard import DMCardParser

LOGGER = logging.getLogger('sLogger')


class InvoiceExpirationService:

    @staticmethod
    def invoice_expiration_card(card_id: str) -> List[dict]:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Invoice expiration card service')
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_API_URL)
        invoice_id = card_id.split(':')[0]
        invoice_expiration_data = dm_card_connection.get_invoice_expiration(invoice_id=invoice_id)
        invoice_expiration_result = []
        for invoice_expiration in invoice_expiration_data:
            invoice_expiration_result.append(DMCardParser.invoice_expiration_card(
                invoice_expiration_data=invoice_expiration
            ))
        return invoice_expiration_result
