import logging
import re

from utils.system_messages import CANNOT_CHANGE_CARD_INVOICE_EXPIRATION

LOGGER = logging.getLogger("sLogger")
DATE = slice(-10, None)


class ErrorMessage:

    def cannot_change_expire_invoice_due_recent_changes(self, message: str) -> dict:
        LOGGER.debug('Checking if is error because recent changes was made in card invoice expire')
        regex = re.compile(
            r'Seu vencimento já foi alterado recentemente. Você poderá alterar novamente a partir do dia'
        )
        if re.match(regex, message):
            LOGGER.debug('Cannot change invoice expire date due to a recent change was made')
            return {
                'code': CANNOT_CHANGE_CARD_INVOICE_EXPIRATION.get('code'),
                'message': f'{CANNOT_CHANGE_CARD_INVOICE_EXPIRATION.get("message")} {message[DATE]}'
            }

        return CANNOT_CHANGE_CARD_INVOICE_EXPIRATION
