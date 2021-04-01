import logging
from typing import List, Dict

import settings
from connections.dmcard_legacy import DMCardLegacyConnection
from parsers.dmcard.dmcard_legacy import DMCardLegacyParser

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
        dm_legacy_parser = DMCardLegacyParser()
        invoices = dm_legacy_parser.invoices_parser(invoices=invoices_legacy)
        for invoice in invoices:
            if invoice.get('status') == 'closed' or invoice.get('status') == 'overdue':
                pdf_url = dm_card_legacy_connection.get_pdf_link(
                    data=dm_legacy_parser.data_pdf_link_parser(
                        associated_code=associated_code,
                        invoice_code=invoice.get('invoice_code')
                    )
                )
                invoice['pdf_url'] = pdf_url.strip('\"')
        return invoices
