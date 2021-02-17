class DMCardParser:

    @staticmethod
    def cvc_card(cvc_data: dict) -> dict:
        cvc = {
            'cvc': cvc_data.get('Valor'),
            'total_time': cvc_data.get('JanelaDeTempo'),
            'time_left': cvc_data.get('TempoRestante')

        }
        return cvc
