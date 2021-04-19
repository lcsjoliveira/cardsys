import logging
import settings

from connections.dmcard import DMCardConnection
from parsers.dmcard.dmcard_contact import DMCardContactParser

LOGGER = logging.getLogger('sLogger')


class DMCardContactService:

    @staticmethod
    def get_card_contact(tax_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Getting card contact service')
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        associated = dm_card_connection.get_card_contact(tax_id=tax_id)
        return DMCardContactParser().card_contact(associated=associated)
