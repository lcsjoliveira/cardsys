import logging
import re

from utils.system_messages import CANNOT_CHANGE_CARD_INVOICE_EXPIRATION

LOGGER = logging.getLogger("sLogger")


class ErrorMessage:

    def cannot_change_expire_invoice_due_recent_changes(self, message: str) -> (dict, dict):
        LOGGER.debug("Checking if is error because recent changes was made in card invoice expire")

        if message.get("message"):
            regex = re.compile(r"Erro ao alterar data de vencimento do cartão: Já foi feita uma alteração recente")
            if re.match(regex, message.get("message")):
                LOGGER.debug("Cannot change invoice expire date due to a recent change was made")
                return CANNOT_CHANGE_CARD_INVOICE_EXPIRATION, {}

        return None, None
