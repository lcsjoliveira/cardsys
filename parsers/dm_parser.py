from typing import List
from datetime import datetime, time


class DMCardParser:

    @staticmethod
    def cvc_card(cvc_data: dict) -> dict:
        cvc = {
            'cvc': cvc_data.get('Valor'),
            'total_time': cvc_data.get('JanelaDeTempo'),
            'time_left': cvc_data.get('TempoRestante')

        }
        return cvc

    def __invoice_expiration(self, invoice_expiration: dict) -> dict:
        invoice_expiration = {
            'invoice_expiration': invoice_expiration.get('dia'),
            'better_shop_day': invoice_expiration.get('melhorDiaCompra'),
            'invoice_closing': invoice_expiration.get('diaFechamento'),
            'invoice_expiration_editing': {
                'editable_now': self.is_editable_now(check_time=datetime.now().time()),
                'start_time': '06:00',
                'end_time': '00:00'
            }
        }
        return invoice_expiration

    def invoice_expiration_day(self, invoice_expiration_data: dict) -> List[dict]:
        expirations = invoice_expiration_data.get("possiveisDiasVencimento")
        return [self.__invoice_expiration(invoice_expiration) for invoice_expiration in expirations]

    def is_editable_now(self, check_time, start_time=time(6, 0), end_time=time(0, 0)) -> bool:
        return check_time > start_time or check_time < end_time
