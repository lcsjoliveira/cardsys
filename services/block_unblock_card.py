import logging
import settings
from connections.dmcard import DMCardConnection

LOGGER = logging.getLogger('sLogger')


class BlockUnblockCardService:

    @staticmethod
    def block_card(card_id: str) -> bool:
        LOGGER.debug('Blocking at card service')
        LOGGER.debug(settings.DM_CARD_API_URL)
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_API_URL)
        return dm_card_connection.block_card(card_id=card_id)

    @staticmethod
    def unblock_card(card_id: str) -> bool:
        LOGGER.debug('Unblocking at card service')
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_API_URL)
        return dm_card_connection.unblock_card(card_id=card_id)
