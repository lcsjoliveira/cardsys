from typing import List


class DMCardParser:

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
            'invoice_expiration': invoice_expiration.get('Dia'),
            'better_shop_day': invoice_expiration.get('MelhorDiaCompra'),
            'invoice_closing': invoice_expiration.get('DiaFechamento')
        }
        return invoice_expiration

    def invoice_expiration_day(self, invoice_expirations: List[dict]) -> List[dict]:
        return [self.__invoice_expiration(invoice_expiration) for invoice_expiration in invoice_expirations]
