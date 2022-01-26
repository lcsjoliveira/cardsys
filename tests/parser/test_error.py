import unittest
from datetime import datetime, timedelta

from parsers.dmcard.dmcard import DMCardParser
from parsers.dmcard.error import ErrorMessage
from tests.fixtures.errors_fixture import MESSAGES, ERRORS_RESULT
from utils.system_messages import (
    CARD_NOT_UNBLOCKED,
    UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST,
    UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD,
    UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID,
    UNABLE_TO_INCREASE_LIMIT_NINETY_DAYS,
    UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM,
    PASSWORD_BLOCKED_TOO_MANY_ATTEMPTS,
    INVALID_PASSWORD_TWO_ATTEMPTS,
    INVALID_PASSWORD_ONE_ATTEMPT,
    INVALID_PASSWORD_THREE_ATTEMPT,
    INVALID_CURRENT_PASSWORD_TWO_ATTEMPTS,
    INVALID_CURRENT_PASSWORD_ONE_ATTEMPT,
    INVALID_CURRENT_PASSWORD_THREE_ATTEMPT,
    PASSWORD_CANNOT_BE_BIRTH_DATE,
    PASSWORD_CANNOT_BE_THE_SAME,
    NEW_PASSWORD_IS_INVALID,
    ESTABLISHMENT_DOES_NOT_ALLOW_LIMIT_INCREASE,
    INVALID_CARD,
    CANCELED_CARD,
    MUST_RENEW_PASSWORD_REGISTRATION,
    UNBLOCK_PERMANENT_TOO_MANY_ATTEMPTS,
    UNBLOCK_PERMANENT_ONE_ATTEMPT,
    UNBLOCK_PERMANENT_TWO_ATTEMPTS,
    UNBLOCK_TOKEN_TOO_MANY_ATTEMPTS
)


class CardErrorMessageTest(unittest.TestCase):  # pylint: disable=R0904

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
        assert data == {'days': 39}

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
        assert data == {'days': 41}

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

        message['ResultDescription'] = 'Neste momento não conseguimos aumentar seu limite além do que já está' \
                                       ' disponível hoje. Você já atingiu o limite máximo disponível para o cartão ' \
                                       'DMCARD MASTERCARD, parabéns!'

        msg, data = ErrorMessage().unable_to_increase_limit_reached_maximum(message=message)
        assert msg == UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM
        assert data == {}

    def test_change_password_invalid_password_too_many_attempts(self):
        message = {
            'Message': 'Senha bloqueada por excesso de tentativas de acesso erradas! Entre em contato com o '
                       'SAC.'
        }
        msg, data = ErrorMessage().change_password_invalid_password_too_many_attempts(message=message)
        assert msg == PASSWORD_BLOCKED_TOO_MANY_ATTEMPTS
        assert data == {}

    def test_change_password_invalid_password_three_attempts_left(self):
        message = {
            'Message': 'Contra-senha inválida! 3 tentativas restantes.'
        }
        msg, data = ErrorMessage().change_password_invalid_password_attempts_left(message=message)
        self.assertEqual(msg, INVALID_PASSWORD_THREE_ATTEMPT)
        self.assertEqual(data, {})

    def test_change_password_invalid_password_two_attempts_left(self):
        message = {
            'Message': 'Contra-senha inválida! 2 tentativas restantes.'
        }
        msg, data = ErrorMessage().change_password_invalid_password_attempts_left(message=message)
        assert msg == INVALID_PASSWORD_TWO_ATTEMPTS
        assert data == {}

    def test_change_password_invalid_password_one_attempt_left(self):
        message = {
            'Message': 'Contra-senha inválida!<br/>1 tentativa restante, a senha será bloqueada caso falhe!'
        }
        msg, data = ErrorMessage().change_password_invalid_password_attempts_left(message=message)
        assert msg == INVALID_PASSWORD_ONE_ATTEMPT
        assert data == {}

    def test_change_password_invalid_current_password_three_attempts_left(self):
        message = {
            'Message': 'Senha atual inválida!<br/>3 tentativas restantes.'
        }
        msg, data = ErrorMessage().change_password_invalid_current_password_attempts_left(message=message)
        self.assertEqual(msg, INVALID_CURRENT_PASSWORD_THREE_ATTEMPT)
        self.assertEqual(data, {})

    def test_change_password_invalid_current_password_two_attempts_left(self):
        message = {
            'Message': 'Senha atual inválida!<br/>2 tentativas restantes.'
        }
        msg, data = ErrorMessage().change_password_invalid_current_password_attempts_left(message=message)
        assert msg == INVALID_CURRENT_PASSWORD_TWO_ATTEMPTS
        assert data == {}

    def test_change_password_invalid_current_password_one_attempt_left(self):
        message = {
            'Message': 'Senha atual inválida! 1 tentativa restante, a senha será bloqueada caso falhe!'
        }
        msg, data = ErrorMessage().change_password_invalid_current_password_attempts_left(message=message)
        assert msg == INVALID_CURRENT_PASSWORD_ONE_ATTEMPT
        assert data == {}

    def test_change_password_new_password_cannot_be_birth_date(self):
        message = {
            'Message': 'Para a sua segurança, a senha não deve conter números repetidos em sequência, e não pode ser '
                       'a sua data de nascimento. Tente novamente.'
        }
        msg, data = ErrorMessage().change_password_new_password_cannot_be_birth_date(message=message)
        assert msg == PASSWORD_CANNOT_BE_BIRTH_DATE
        assert data == {}

    def test_change_password_new_password_cannot_be_the_same_as_the_current(self):
        message = {
            'Message': 'Nova senha deve ser diferente da atual!'
        }
        msg, data = ErrorMessage().change_password_new_password_cannot_be_the_same_as_the_current(message=message)
        assert msg == PASSWORD_CANNOT_BE_THE_SAME
        assert data == {}

    def test_change_password_new_password_is_invalid(self):
        message = {
            'Message': 'Nova senha informada inválida!'
        }
        msg, data = ErrorMessage().change_password_new_password_is_invalid(message=message)
        assert msg == NEW_PASSWORD_IS_INVALID
        assert data == {}

    def test_establishment_does_not_allow_limit_increase(self):
        message = {
            "ResultCode": 50,
            "ResultStatus": False,
            "ResultDescription": 'No momento o cartão MERCADINHO PIRATININGA'
                                 ' não está avaliando pedidos de aumento de limite.'
        }

        msg, data = ErrorMessage().establishment_does_not_allow_limit_increase(message=message)
        assert msg == ESTABLISHMENT_DOES_NOT_ALLOW_LIMIT_INCREASE
        assert data == {
            "name": "MERCADINHO PIRATININGA"
        }

    def test_validate_password_invalid_card(self):
        message = {
            'Message': 'Cartão inválido! Entre em contato com o SAC.'
        }
        msg, data = ErrorMessage().validate_password_invalid_card(message=message)
        assert msg == INVALID_CARD
        assert data == {}

    def test_validate_password_card_canceled(self):
        message = {
            'Message': 'Cartão cancelado! Entre em contato com o SAC.'
        }
        msg, data = ErrorMessage().validate_password_card_canceled(message=message)
        assert msg == CANCELED_CARD
        assert data == {}

    def test_validate_password_renew_registration(self):
        message = {
            'Message': 'Prezado cliente, é necessário dirigir-se a loja para realizar (re)cadastramento de sua senha. '
                       'Qualquer dúvida em contato com o SAC.'
        }
        msg, data = ErrorMessage().validate_password_renew_registration(message=message)
        assert msg == MUST_RENEW_PASSWORD_REGISTRATION
        assert data == {}

    def test_unblock_permanent_invalid_too_many_attempts(self):
        message = {
            'Message': 'Cartão excedeu numero de tentativas.'
        }
        msg, data = ErrorMessage().unblock_permanent_invalid_too_many_attempts(message=message)
        assert msg == UNBLOCK_PERMANENT_TOO_MANY_ATTEMPTS
        assert data == {}

    def test_unblock_permanent_invalid_one_attempt_left(self):
        message = {
            'Message': 'Dados inválidos, 1 tentativa restante'
        }
        msg, data = ErrorMessage().unblock_permanent_invalid_one_attempt_left(message=message)
        assert msg == UNBLOCK_PERMANENT_ONE_ATTEMPT
        assert data == {}

    def test_unblock_permanent_invalid_two_attempts_left(self):
        message = {
            'Message': 'Dados inválidos, 2 tentativas restantes'
        }
        msg, data = ErrorMessage().unblock_permanent_invalid_two_attempts_left(message=message)
        assert msg == UNBLOCK_PERMANENT_TWO_ATTEMPTS
        assert data == {}

    def test_unblock_token_invalid_too_many_attempts(self):
        message = {
            'Message': 'Você excedeu o número de tentativas, favor entrar em contato com nosso SAC.'
        }
        msg, data = ErrorMessage().unblock_token_invalid_too_many_attempts(message=message)
        assert msg == UNBLOCK_TOKEN_TOO_MANY_ATTEMPTS
        assert data == {}

    def test_card_not_unblocked(self):
        message = {
            'Message': 'ERRO:DESBLOQUEIO NÃO REALIZADO - CLIENTE DEVE CONTATAR O SAC DESCRIÇÃO:Para realizar '
            'desbloqueio deste cartão é necessário que o cliente entre em contato com o nosso Serviço de Atendimento '
            'ao Cliente (SAC).'
        }
        msg, data = ErrorMessage().card_not_unblocked(message=message)
        assert msg == CARD_NOT_UNBLOCKED
        assert data == {}

    def test_all_error_messages(self):
        result = [DMCardParser.error_message(message=message) for message in MESSAGES]
        assert result == ERRORS_RESULT
