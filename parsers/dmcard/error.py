import logging
import re

from utils.system_messages import (
    INVALID_PASSWORD_ONE_ATTEMPT,
    INVALID_PASSWORD_TWO_ATTEMPTS,
    CARD_BLOCKED_TOO_MANY_ATTEMPTS,
    CANNOT_CHANGE_CARD_INVOICE_EXPIRATION
)

LOGGER = logging.getLogger("sLogger")
DATE = slice(-10, None)


class ErrorMessage:

    def change_password_invalid_password_two_attempts_left(self, message: dict) -> (dict, dict):
        LOGGER.debug("Checking if the error is invalid password with two attempts left")
        if message.get("Message"):
            regex = re.compile(r"Contra-senha inválida!<br/>2 tentativas restantes")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Invalid password, two attempts left")
                return INVALID_PASSWORD_TWO_ATTEMPTS, {}

        return None, None

    def change_password_invalid_password_one_attempt_left(self, message: dict) -> (dict, dict):
        LOGGER.debug("Checking if the error is invalid password with one attempt left")
        if message.get("Message"):
            regex = re.compile(r"Contra-senha inválida!<br/>1 tentativa restante, a senha será bloqueada caso falhe!")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Invalid password, one attempt left")
                return INVALID_PASSWORD_ONE_ATTEMPT, {}

        return None, None

    def change_password_invalid_password_too_many_attempts(self, message: dict) -> (dict, dict):
        LOGGER.debug("Checking if the error is invalid password with too many attempts")
        if message.get("Message"):
            regex = re.compile(
                r"Senha bloqueada por excesso de tentativas de acesso erradas! Entre em contato com o SAC.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Card blocked due to too many attempts")
                return CARD_BLOCKED_TOO_MANY_ATTEMPTS, {}

        return None, None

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
