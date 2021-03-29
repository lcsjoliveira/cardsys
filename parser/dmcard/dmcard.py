import logging
from urllib.parse import quote

from parser.dmcard.error import ErrorMessage
from utils.system_messages import COMUNICATION_ERROR

LOGGER = logging.getLogger("sLogger")


class DMCardParser:

    @staticmethod
    def error_message(message: dict) -> (dict, dict):
        LOGGER.debug("parsing message error from DMCard")
        error_translate = ErrorMessage()

        validations = [
            func for func in dir(ErrorMessage) if callable(getattr(ErrorMessage, func)) and not func.startswith("_")
        ]

        for validation in validations:
            message_response, data = getattr(error_translate, validation)(message)
            if message_response:
                return message_response, data

        LOGGER.error(f"DMCard message is not mapped - {message}")

        return COMUNICATION_ERROR, {}

    @staticmethod
    def transaction_parser(transaction: dict) -> dict:
        return {
            "type": transaction.get("tipoLancamento").lower(),
            "description": transaction.get("descricao"),
            "value": transaction.get("valor"),
            "invoice_code": transaction.get("codigoFatura"),
            "date": transaction.get("dataLancamento")
        }

    @staticmethod
    def encode_card_id(card_id: str) -> str:
        return quote(card_id)

    @staticmethod
    def update_card_invoice_expiration_date_parser(response: dict) -> dict:
        invoice_expiration = response.get('diaVencimento')
        return {
            "invoice_expiration": invoice_expiration
        }
