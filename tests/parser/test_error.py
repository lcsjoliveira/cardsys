import unittest
from datetime import datetime, timedelta

from parsers.dmcard.error import ErrorMessage
from utils.system_messages import (
    UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST,
    UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD
)


class CardErrorMessageTest(unittest.TestCase):

    def test_unable_to_increase_limit_recent_request(self):
        enable_day = datetime.now().date() + timedelta(days=40)
        enable_day = enable_day.strftime('%d/%m/%Y')
        message = {
            'ResultCode': 2,
            'ResultStatus': False,
            'ResultDescription': f'Fizemos uma alteração no seu limite há pouco tempo. Pedimos que espere um pouco '
                                 f'para fazer uma nova solicitação. Você poderá solicitar novamente '
                                 f'a partir do dia {enable_day}. Dica: Pagar suas faturas sempre em dia '
                                 f'melhora suas chances de aumentar seu limite :)'
        }
        msg, data = ErrorMessage().unable_to_increase_limit_recent_request(message=message)
        assert msg == UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST
        assert data == {'days': 40}

    def test_unable_to_increase_limit_recent_created_card(self):
        enable_day = datetime.now().date() + timedelta(days=42)
        enable_day = enable_day.strftime('%d/%m/%Y')
        message = {
            'ResultCode': 15,
            'ResultStatus': False,
            'ResultDescription': f'Você fez seu cartão recentemente. Pedimos para que espere um pouco para solicitar '
                                 f'um aumento de limite. Você poderá solicitar a partir do dia {enable_day}. Dica: '
                                 f'Pagar suas faturas sempre em dia melhora suas chances de aumentar seu limite :)'
        }
        msg, data = ErrorMessage().unable_to_increase_limit_recent_created_card(message=message)
        assert msg == UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD
        assert data == {'days': 42}
