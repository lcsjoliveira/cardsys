import logging

from parser.dmcard.error import ErrorMessage
from utils.system_messages import COMUNICATION_ERROR

LOGGER = logging.getLogger("sLogger")


class DMCardParser:
    def error_message(self, message: dict) -> (dict, dict):
        LOGGER.debug("parsing message error from DMCard")
        error_translate = ErrorMessage()

        validations = [
            func for func in dir(ErrorMessage) if callable(getattr(ErrorMessage, func)) and not func.startswith("__")
        ]

        for validation in validations:
            message_response, data = getattr(error_translate, validation)(message)
            if message_response:
                return message_response, data

        LOGGER.error(f"DMCard message is not mapped - {message}")

        return COMUNICATION_ERROR, {}
