from datetime import time, datetime
from urllib.parse import quote
from typing import List


class DMCardParser:

    @staticmethod
    def cvc_card(cvc_data: dict) -> dict:
        cvc = {
            'cvc': cvc_data.get('CVC'),
            'total_time': cvc_data.get('TempoTotal'),
            'time_left': cvc_data.get('TempoValidade')

        }

        return cvc

    def card_id_to_dmcard(self, card_id: str) -> str:
        card_id_parsed = card_id.replace('_', ':')
        return quote(card_id_parsed.encode('utf-8'))

    def __invoice_expiration(self, invoice_expiration: dict) -> dict:
        invoice_expiration = {
            'invoice_expiration': invoice_expiration.get('Dia'),
            'better_shop_day': invoice_expiration.get('MelhorDiaCompra'),
            'invoice_closing': invoice_expiration.get('DiaFechamento'),
            'invoice_expiration_editing': {
                'editable_now': self.is_editable_now(check_time=datetime.now().time()),
                'start_time': '06:00',
                'end_time': '00:00'
            }
        }
        return invoice_expiration

    def invoice_expiration_day(self, invoice_expirations: List[dict]) -> List[dict]:
        return [self.__invoice_expiration(invoice_expiration) for invoice_expiration in invoice_expirations]

    def is_editable_now(self, check_time, start_time=time(6, 0), end_time=time(0, 0)) -> bool:
        return check_time > start_time or check_time < end_time

    def service_validate_password(self, data: dict) -> bool:
        password = data.get('password')
        if len(password) != 4 or len(password) != 6:
            return False
        return True
