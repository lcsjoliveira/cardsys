import logging
import settings
from connections.dmcard import DMCardConnection
from parsers.dm_parser import DMCardParser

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
        dm_parser = DMCardParser()
        card_id = dm_parser.card_id_to_dmcard(card_id=card_id)

        dm_card_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        return dm_card_connection.block_card(tax_id=tax_id, card_id=card_id)

    @staticmethod
    def unblock_card(tax_id: str, card_id: str) -> bool:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('Unblocking at card service')
        dm_parser = DMCardParser()
        card_id = dm_parser.card_id_to_dmcard(card_id=card_id)

        dm_card_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        return dm_card_connection.unblock_card(tax_id=tax_id, card_id=card_id)
