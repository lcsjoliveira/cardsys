import logging
from typing import List

import re

from parsers.dmcard.error import ErrorMessage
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
    def cvc_card(cvc_data: dict) -> dict:
        cvc = {
            'cvc': cvc_data.get('Valor'),
            'total_time': cvc_data.get('JanelaDeTempo'),
            'time_left': cvc_data.get('TempoRestante')

        }
        return cvc

    @staticmethod
    def __invoice_expiration(invoice_expiration: dict) -> dict:
        invoice_expiration = {
            'invoice_expiration': invoice_expiration.get('dia'),
            'better_shop_day': invoice_expiration.get('melhorDiaCompra'),
            'invoice_closing': invoice_expiration.get('diaFechamento')
        }
        return invoice_expiration

    def invoice_expiration_day(self, invoice_expiration_data: dict) -> List[dict]:
        expirations = invoice_expiration_data.get("possiveisDiasVencimento")
        return [self.__invoice_expiration(invoice_expiration) for invoice_expiration in expirations]

    @staticmethod
    def update_card_invoice_expiration_date_parser(response: dict) -> dict:
        invoice_expiration = response.get('diaVencimento')
        return {
            "invoice_expiration": invoice_expiration
        }

    def validate_password_payload(self, password: str, card_end: str) -> dict:
        return {
            'Password': password,
            'CardEnd': card_end
        }

    def unblock_permanent_payload(self, payload: dict, unblock_values: dict) -> dict:
        payload = {
            'numerocartao': unblock_values.get('card_number'),
            'validade': unblock_values.get('expiration_date'),
            'token': payload.get('token')
        }
        LOGGER.debug(f"unblock_permanent_payload: {payload}")
        return payload

    def unblock_token_payload(self, payload: dict) -> dict:
        return {
            'ultimosDigitos': payload.get('card_end'),
            'validade': payload.get('expiration_date').replace('/', '')
        }

    def unblock_permanent_cache_payload(self, payload: dict, response: dict) -> dict:
        return {
            'card_number': response.get('NumeroCartao'),
            'expiration_date': payload.get('expiration_date').replace('/', '')
        }

    def extract_cellphone(self, response: dict) -> dict:
        try:
            message = response.get('Mensagem')
            value_match = re.search(r'\*+[0-9]+', message)
            return {'cellphone': value_match.group(0)}
        except (AttributeError, TypeError):
            return {'cellphone': ''}
