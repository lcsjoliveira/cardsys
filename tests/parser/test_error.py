import unittest
from datetime import datetime, timedelta

from parsers.dmcard.error import ErrorMessage
from utils.system_messages import (
    UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST,
    UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD,
    UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID,
    UNABLE_TO_INCREASE_LIMIT_NINETY_DAYS,
    UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM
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

    def test_unable_to_increase_limit_user_only_paid(self):
        message = {
            'ResultCode': 3,
            'ResultStatus': False,
            'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                                 'hoje. Você poderá ter um aumento de limite caso pague 4 faturas seguidas em seu '
                                 'valor integral (sem atrasar, sem pagar o mínimo e etc). Você já pagou 2 das 4 '
                                 'faturas necessárias para seu aumento de limite! :)'
        }
        msg, data = ErrorMessage().unable_to_increase_limit_user_only_paid(message=message)
        assert msg == UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID
        assert data == {'invoices_paid': 2}

    def test_unable_to_increase_limit_user_no_paid(self):
        message = {
            'ResultCode': 3,
            'ResultStatus': False,
            'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                                 'hoje. Você poderá ter um aumento de limite caso pague 4 faturas seguidas em seu '
                                 'valor integral (sem atrasar, sem pagar o mínimo e etc). A próxima fatura a ser paga '
                                 'será a primeira das 4 faturas necessárias para seu aumento de limite! :)'
        }
        msg, data = ErrorMessage().unable_to_increase_limit_user_no_paid(message=message)
        assert msg == UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID
        assert data == {'invoices_paid': 0}

    def test_unable_to_increase_limit_ninety_days(self):
        message = {
            'ResultCode': 5,
            'ResultStatus': False,
            'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                                 'hoje.'
        }
        msg, data = ErrorMessage().unable_to_increase_limit_ninety_days(message=message)
        assert msg == UNABLE_TO_INCREASE_LIMIT_NINETY_DAYS
        assert data == {'days': 90}

    def test_unable_to_increase_limit_reached_maximum(self):
        message = {
            'ResultCode': 3,
            'ResultStatus': False,
            'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                                 'hoje. Você já atingiu o limite máximo disponível para o cartão DMCARD MASTERCARD, '
                                 'parabéns! ;)'
        }
        msg, data = ErrorMessage().unable_to_increase_limit_reached_maximum(message=message)
        assert msg == UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM
        assert data == {}
