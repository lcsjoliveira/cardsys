import logging
import settings
from connections.dmcard import DMCardConnection
from parsers.dm_parser import DMCardParser

LOGGER = logging.getLogger('sLogger')


class CVCCardService:

    @staticmethod
    def cvc_card(card_id: str, tax_id: str) -> dict:
        """
            Exceptions:
                - utilslib.exceptions.server.RequestError: Raises when response is different of the expected
                - utilslib.exceptions.server.ServerException: Raises when fails to connect of the server
        """
        LOGGER.debug('CVC at cvc_card service')
        dm_parser = DMCardParser()
        card_id = dm_parser.card_id_to_dmcard(card_id=card_id)

        dm_card_connection = DMCardConnection(host=settings.DM_CARD_PROXY_API_URL)
        cvc_data = dm_card_connection.get_cvc(card_id=card_id, tax_id=tax_id)
        return DMCardParser.cvc_card(cvc_data=cvc_data)
