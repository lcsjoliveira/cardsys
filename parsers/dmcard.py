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
    def invoice_expiration_card(invoice_expiration_data: dict) -> dict:
        invoice_expiration = {
            'invoice_expiration': invoice_expiration_data.get('dia'),
            'better_shop_day': invoice_expiration_data.get('melhorDiaCompra'),
            'invoice_closing': invoice_expiration_data.get('diaFechamento')
        }
        return invoice_expiration
