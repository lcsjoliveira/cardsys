import logging
import traceback

from authlib.authlib import require_authentication
from utilslib import response_generator
from utilslib.exceptions.server import RequestError, ServerException

from services.block_unblock_card import BlockUnblockCardService
from utils.system_messages import (
    BLOCK_CARD,
    UNBLOCK_CARD,
    CARD_NOT_FOUND,
    CRITICAL_ERROR,
    SERVICE_UNAVAILABLE
)

LOGGER = logging.getLogger('sLogger')


class BlockUnblockCardAction:

    @require_authentication
    async def block_card(self, request, account_data):
        """
        '/cards/v1/card/{card_id}/block':
          parameters:
            - in: path
              name: card_id
              type: string
              required: true
              description: Card ID
        """
        try:
            LOGGER.debug('Blocking card')
            card_id = request.path_params.get('card_id')
            tax_id = account_data.get('account').get('tax_id')
            if BlockUnblockCardService.block_card(tax_id=tax_id, card_id=card_id):
                return response_generator.generate(
                    message=[BLOCK_CARD],
                    status_code=200,
                    token=account_data.get('token')
                )

        except RequestError:
            LOGGER.debug('Invalid or non-existent card id')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.debug('The server to block card is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on block card')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def unblock_card(self, request, account_data):
        """
        '/cards/v1/card/{card_id}/unblock':
          parameters:
            - in: path
              name: card_id
              type: string
              required: true
              description: Card ID
        """
        try:
            LOGGER.debug('Unblocking card')
            card_id = request.path_params.get('card_id')
            tax_id = account_data.get('account').get('tax_id')
            if BlockUnblockCardService.unblock_card(tax_id=tax_id, card_id=card_id):
                return response_generator.generate(
                    message=[UNBLOCK_CARD],
                    status_code=200,
                    token=account_data.get('token')
                )
        except RequestError:
            LOGGER.debug('Invalid or non-existent card id')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.debug('The server to unblock card is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on unblock card')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )
