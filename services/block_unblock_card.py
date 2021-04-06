import logging
import settings
from connections.dmcard import DMCardConnection

LOGGER = logging.getLogger('sLogger')


class BlockUnblockCardService:

    @staticmethod
    def block_card(tax_id: str, card_id: str) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Blocking at card service')
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_API_URL)
        return dm_card_connection.block_card(tax_id=tax_id, card_id=card_id)

    @staticmethod
    def unblock_card(tax_id: str, card_id: str) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Unblocking at card service')
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_API_URL)
        return dm_card_connection.unblock_card(tax_id=tax_id, card_id=card_id)
