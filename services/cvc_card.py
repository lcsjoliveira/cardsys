import logging
import settings
from connections.dmcard import DMCardConnection
from parsers.dmcard import DMCardParser

LOGGER = logging.getLogger('sLogger')


class CVCCardService:

    @staticmethod
    def cvc_card(card_id: str) -> dict:
        LOGGER.debug('CVC at cvc_card service')
        dm_card_connection = DMCardConnection(host=settings.DM_CARD_API_URL)
        cvc_data = dm_card_connection.cvc_card(card_id=card_id)
        cvc = DMCardParser.cvc_card(cvc_data=cvc_data)
        return cvc
