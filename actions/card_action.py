"""Module to handler requests to card actions"""
import logging
import traceback

from services.api.card_service import CardService, RetrieveCardFailedException
from authlib.authlib import require_authentication
from utilslib import response_generator
from utils.system_messages import CRITICAL_ERROR, PROBLEM_RETRIEVING_CARDS

LOGGER = logging.getLogger('sLogger')


class CardAction:
    """CardAction has methods to handle HTTP requests to cards actions"""
    
    @require_authentication
    async def search_customer_cards(self, request, account_data):
        try:
            tax_id = account_data["account"]["tax_id"]

            card_interface = CardService()
            customer_cards_retrieved = card_interface.get_customer_cards_by_tax_id(tax_id=tax_id)

            return response_generator.generate({"cards": customer_cards_retrieved}, [],
                                    token=account_data["token"])

        except RetrieveCardFailedException as ex:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(ex)
            
            return response_generator.generate({}, [PROBLEM_RETRIEVING_CARDS],
                                    status_code=500,
                                    token=account_data["token"])

        except Exception as ex:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(ex)

            return response_generator.generate({}, [CRITICAL_ERROR],
                                    status_code=500,
                                    token=account_data["token"])
