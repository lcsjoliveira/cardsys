import unittest
from datetime import datetime

from parsers.dmcard.error import ErrorMessage
from utils.system_messages import UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST, UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD


class CardErrorMessageTest(unittest.TestCase):

    def test_unable_to_increase_limit_recent_request(self):
        message = {
            'ResultCode': 2,
            'ResultStatus': False,
            'ResultDescription': 'Fizemos uma alteração no seu limite há pouco tempo. Pedimos que espere um pouco '
                                 'para fazer uma nova solicitação. Você poderá solicitar novamente a partir do dia '
                                 '05/05/2021. Dica: Pagar suas faturas sempre em dia melhora suas chances de aumentar '
                                 'seu limite :)'
        }
        error_message = ErrorMessage()
        today = datetime.strptime('22/04/2021', '%d/%m/%Y').date()
        msg, data = error_message.unable_to_increase_limit_recent_request(message=message, today=today)
        assert msg == UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST
        assert data == {'days': 13}

    def test_unable_to_increase_limit_recent_created_card(self):
        message = {
            'ResultCode': 15,
            'ResultStatus': False,
            'ResultDescription': 'Você fez seu cartão recentemente. Pedimos para que espere um pouco para solicitar '
                                 'um aumento de limite. Você poderá solicitar a partir do dia 19/07/2021. Dica: Pagar '
                                 'suas faturas sempre em dia melhora suas chances de aumentar seu limite :)'
        }
        error_message = ErrorMessage()
        today = datetime.strptime('22/04/2021', '%d/%m/%Y').date()
        msg, data = error_message.unable_to_increase_limit_recent_created_card(message=message, today=today)
        assert msg == UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD
        assert data == {'days': 88}
