from datetime import datetime, timedelta

from utils.system_messages import (
    INVALID_PASSWORD_TWO_ATTEMPTS,
    INVALID_PASSWORD_ONE_ATTEMPT,
    INVALID_CURRENT_PASSWORD_TWO_ATTEMPTS,
    INVALID_CURRENT_PASSWORD_ONE_ATTEMPT,
    PASSWORD_BLOCKED_TOO_MANY_ATTEMPTS,
    PASSWORD_CANNOT_BE_BIRTH_DATE,
    PASSWORD_CANNOT_BE_THE_SAME,
    NEW_PASSWORD_IS_INVALID,
    UNABLE_TO_CHANGE_PASSWORD,
    CANNOT_CHANGE_CARD_INVOICE_EXPIRATION,
    UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST,
    UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD,
    UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID,
    UNABLE_TO_INCREASE_LIMIT_NINETY_DAYS,
    UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM,
    ESTABLISHMENT_DOES_NOT_ALLOW_LIMIT_INCREASE,
    COMUNICATION_ERROR,
    INVALID_CARD,
    CANCELED_CARD,
    MUST_RENEW_PASSWORD_REGISTRATION,
    UNBLOCK_PERMANENT_TOO_MANY_ATTEMPTS,
    UNBLOCK_PERMANENT_ONE_ATTEMPT,
    UNBLOCK_PERMANENT_TWO_ATTEMPTS,
    UNBLOCK_TOKEN_TOO_MANY_ATTEMPTS
)

ENABLE_DAY = (datetime.now().date() + timedelta(days=40)).strftime('%d/%m/%Y')

ERRORS_RESULT = [
    (INVALID_PASSWORD_TWO_ATTEMPTS, {}),
    (INVALID_PASSWORD_ONE_ATTEMPT, {}),
    (INVALID_CURRENT_PASSWORD_TWO_ATTEMPTS, {}),
    (INVALID_CURRENT_PASSWORD_ONE_ATTEMPT, {}),
    (PASSWORD_BLOCKED_TOO_MANY_ATTEMPTS, {}),
    (PASSWORD_CANNOT_BE_BIRTH_DATE, {}),
    (PASSWORD_CANNOT_BE_THE_SAME, {}),
    (NEW_PASSWORD_IS_INVALID, {}),
    (UNABLE_TO_CHANGE_PASSWORD, {}),
    (CANNOT_CHANGE_CARD_INVOICE_EXPIRATION, {'expiration_date': '25/09/2021'}),
    (UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST, {'days': 40}),
    (UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD, {'days': 40}),
    (UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID, {'invoices_paid': 2}),
    (UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID, {'invoices_paid': 0}),
    (UNABLE_TO_INCREASE_LIMIT_NINETY_DAYS, {'days': 90}),
    (UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM, {}),
    (ESTABLISHMENT_DOES_NOT_ALLOW_LIMIT_INCREASE, {"name": "MERCADINHO PIRATININGA"}),
    (INVALID_CARD, {}),
    (CANCELED_CARD, {}),
    (MUST_RENEW_PASSWORD_REGISTRATION, {}),
    (UNBLOCK_PERMANENT_TWO_ATTEMPTS, {}),
    (UNBLOCK_PERMANENT_ONE_ATTEMPT, {}),
    (UNBLOCK_PERMANENT_TOO_MANY_ATTEMPTS, {}),
    (UNBLOCK_TOKEN_TOO_MANY_ATTEMPTS, {}),
    (COMUNICATION_ERROR, {})
]

MESSAGES = [
    {
        'Message': 'Contra-senha inválida! 2 tentativas restantes.'
    },
    {
        'Message': 'Contra-senha inválida!<br/>1 tentativa restante, a senha será bloqueada caso falhe!'
    },
    {
        'Message': 'Senha atual inválida!<br/>2 tentativas restantes.'
    },
    {
        'Message': 'Senha atual inválida! 1 tentativa restante, a senha será bloqueada caso falhe!'
    },
    {
        'Message': 'Senha bloqueada por excesso de tentativas de acesso erradas! Entre em contato com o '
                   'SAC.'
    },
    {
        'Message': 'Para a sua segurança, a senha não deve conter números repetidos em sequência, e não pode ser '
                   'a sua data de nascimento. Tente novamente.'
    },
    {
        'Message': 'Nova senha deve ser diferente da atual!'
    },
    {
        'Message': 'Nova senha informada inválida!'
    },
    {
        'Message': 'Ação não permitida. Por favor entre em contato com o SAC.'
    },
    {
        'Message': 'Seu vencimento já foi alterado recentemente. Você poderá alterar novamente a partir do dia '
                   '25/09/2021'
    },
    {
        'ResultCode': 2,
        'ResultStatus': False,
        'ResultDescription': f'Fizemos uma alteração no seu limite há pouco tempo. Pedimos que espere um pouco '
                             f'para fazer uma nova solicitação. Você poderá solicitar novamente '
                             f'a partir do dia {ENABLE_DAY}. Dica: Pagar suas faturas sempre em dia '
                             f'melhora suas chances de aumentar seu limite :)'
    },
    {
        'ResultCode': 15,
        'ResultStatus': False,
        'ResultDescription': f'Você fez seu cartão recentemente. Pedimos para que espere um pouco para solicitar '
                             f'um aumento de limite. Você poderá solicitar a partir do dia {ENABLE_DAY}. Dica: '
                             f'Pagar suas faturas sempre em dia melhora suas chances de aumentar seu limite :)'
    },
    {
        'ResultCode': 3,
        'ResultStatus': False,
        'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                             'hoje. Você poderá ter um aumento de limite caso pague 4 faturas seguidas em seu '
                             'valor integral (sem atrasar, sem pagar o mínimo e etc). Você já pagou 2 das 4 '
                             'faturas necessárias para seu aumento de limite! :)'
    },
    {
        'ResultCode': 3,
        'ResultStatus': False,
        'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                             'hoje. Você poderá ter um aumento de limite caso pague 4 faturas seguidas em seu '
                             'valor integral (sem atrasar, sem pagar o mínimo e etc). A próxima fatura a ser paga '
                             'será a primeira das 4 faturas necessárias para seu aumento de limite! :)'
    },
    {
        'ResultCode': 5,
        'ResultStatus': False,
        'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                             'hoje.'
    },
    {
        'ResultCode': 3,
        'ResultStatus': False,
        'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                             'hoje. Você já atingiu o limite máximo disponível para o cartão DMCARD MASTERCARD, '
                             'parabéns! ;)'
    },
    {
        "ResultCode": 50,
        "ResultStatus": False,
        "ResultDescription": "No momento o cartão MERCADINHO PIRATININGA"
                             " não está avaliando pedidos de aumento de limite."
    },
    {
        "Message": "Cartão inválido! Entre em contato com o SAC."
    },
    {
        "Message": "Cartão cancelado! Entre em contato com o SAC."
    },
    {
        "Message": "Prezado cliente, é necessário dirigir-se a loja para realizar (re)cadastramento de sua senha. "
                   "Qualquer dúvida em contato com o SAC."
    },
    {
        "message": "Dados inválidos, 2 tentativas restantes"
    },
    {
        "message": "Dados inválidos, 1 tentativas restantes"
    },
    {
        "message": "Cartão excedeu numero de tentativas."
    },
    {
        "message": "Você excedeu o número de tentativas, favor entrar em contato com nosso SAC."
    },
    {
        'Not': 'mapping'
    }

]
