import logging
import re
from datetime import datetime, timedelta, date
from typing import Tuple, Dict

from utils.system_messages import (
    CARD_NOT_UNBLOCKED,
    INVALID_PASSWORD,
    PASSWORD_BLOCKED_TOO_MANY_ATTEMPTS,
    CANNOT_CHANGE_CARD_INVOICE_EXPIRATION,
    UNABLE_TO_CHANGE_PASSWORD,
    UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST,
    UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD,
    UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID,
    UNABLE_TO_INCREASE_LIMIT_NINETY_DAYS,
    UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM,
    INVALID_CURRENT_PASSWORD,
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
    UNBLOCK_TOKEN_TOO_MANY_ATTEMPTS,
    UNBLOCK_INVALID_DATA_CARD,
    ECOINVOICE_NOT_POSSIBLE,
    INVALID_EMAIL,
    EMAIL_IS_ALREADY_IN_USE,
    FAILED_TO_CHANGE_INVOICE_EXPIRE_DAY,
    NOT_POSSIBLE_CHANGE_DUE_DATE
)

LOGGER = logging.getLogger("sLogger")


class ErrorMessage:  # pylint: disable=R0904

    @staticmethod
    def __get_error_message_by_prefix(message: dict, message_prefix: str,
                                      messages_translated: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        if message.get("Message") and isinstance(message.get("Message"), str):
            if message.get('Message').startswith(message_prefix):
                value_match = re.search(r'[0-9]', message.get('Message'))
                if value_match:
                    try:
                        attempts_left = int(value_match.group())
                        LOGGER.debug(f"Invalid password, {attempts_left} attempts left")
                        return messages_translated.get(attempts_left), {}
                    except Exception:
                        LOGGER.debug('Was not possible to cast matched number')
        return None, None

    @staticmethod
    def change_password_invalid_password_attempts_left(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is invalid password with attempts left")
        message_prefix = 'Contra-senha inválida!'
        message_translated, _ = ErrorMessage.__get_error_message_by_prefix(
            message=message, message_prefix=message_prefix, messages_translated=INVALID_PASSWORD
        )
        return message_translated, _

    @staticmethod
    def change_password_invalid_current_password_attempts_left(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is invalid current password with attempts left")
        message_prefix = 'Senha atual inválida!'
        message_translated, _ = ErrorMessage.__get_error_message_by_prefix(
            message=message, message_prefix=message_prefix, messages_translated=INVALID_CURRENT_PASSWORD
        )
        return message_translated, _

    @staticmethod
    def change_password_invalid_password_too_many_attempts(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is invalid password with too many attempts")
        if message.get("Message"):
            regex = re.compile(
                r"Senha bloqueada por excesso de tentativas de acesso erradas! Entre em contato com o SAC.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Password blocked due to too many attempts")
                return PASSWORD_BLOCKED_TOO_MANY_ATTEMPTS, {}

        return None, None

    @staticmethod
    def change_password_new_password_cannot_be_birth_date(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is new password cannot be birth date")
        if message.get("Message"):
            regex = re.compile(
                r"Para a sua segurança, a senha não deve conter números repetidos em sequência, "
                r"e não pode ser a sua data de nascimento. Tente novamente.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("New password cannot be birth date")
                return PASSWORD_CANNOT_BE_BIRTH_DATE, {}

        return None, None

    @staticmethod
    def change_password_new_password_cannot_be_the_same_as_the_current(
            message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is new password cannot be the same as the current")
        if message.get("Message"):
            regex_1 = re.compile(r"Nova senha deve ser diferente da atual!")
            regex_2 = re.compile(r"Nova senha deve ser diferente da senha atual!")
            if re.match(regex_1, message.get("Message")) or re.match(regex_2, message.get("Message")):
                LOGGER.debug("New password cannot be the same as the current")
                return PASSWORD_CANNOT_BE_THE_SAME, {}

        return None, None

    @staticmethod
    def change_password_new_password_is_invalid(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is new password is invalid")
        if message.get("Message"):
            regex = re.compile(r"Nova senha informada inválida!")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("New password is invalid")
                return NEW_PASSWORD_IS_INVALID, {}

        return None, None

    @staticmethod
    def unable_to_change_password(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is unable to change password")
        if message.get("Message"):
            regex_1 = re.compile(r"Ação não permitida. Por favor entre em contato com o SAC.")
            regex_2 = re.compile(r"Não permitido a alteração de Senha para conta bloqueada!")
            if re.match(regex_1, message.get("Message")) or re.match(regex_2, message.get("Message")):
                LOGGER.debug("Unable to change password")
                return UNABLE_TO_CHANGE_PASSWORD, {}

        return None, None

    @staticmethod
    def cannot_change_expire_invoice_due_recent_changes(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug('Checking if is error because recent changes was made in card invoice expire')
        if message.get("Message"):
            regex = re.compile(r'Seu vencimento já foi alterado recentemente. '
                               r'Você poderá alterar novamente a partir do dia (\d{2}/\d{2}/\d{4})')
            value_match = re.match(regex, message.get("Message"))
            if value_match:
                LOGGER.debug('Cannot change invoice expire date due to a recent change was made')
                data = {
                    'expiration_date': value_match.group(1),
                }
                return CANNOT_CHANGE_CARD_INVOICE_EXPIRATION, data

        return None, None

    @staticmethod
    def unable_to_increase_limit_recent_request(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug('Checking if is error because increase limit now due to recent request')
        if message.get('ResultDescription'):
            regex = re.compile(r'Fizemos uma alteração no seu limite há pouco tempo. Pedimos que espere um pouco para '
                               r'fazer uma nova solicitação. Você poderá solicitar novamente a partir do dia (\d{'
                               r'2}/\d{2}/\d{4}). Dica: Pagar suas faturas sempre em dia melhora suas chances de '
                               r'aumentar seu limite')
            value_match = re.match(regex, message.get('ResultDescription'))
            if value_match:
                LOGGER.debug('Cannot increase limit now due to recent request')
                tomorrow = date.today() + timedelta(days=1)
                enable_day = datetime.strptime(value_match.group(1), '%d/%m/%Y').date()
                days = (enable_day - tomorrow).days
                data = {
                    'days': days
                }
                return UNABLE_TO_INCREASE_LIMIT_RECENT_REQUEST, data

        return None, None

    @staticmethod
    def unable_to_increase_limit_recent_created_card(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug('Checking if is error because increase limit now due to recently created card')
        if message.get('ResultDescription'):
            regex = re.compile(r'Você fez seu cartão recentemente. Pedimos para que espere um pouco para solicitar '
                               r'um aumento de limite. Você poderá solicitar a partir do dia (\d{2}/\d{2}/\d{4}). '
                               r'Dica: Pagar suas faturas sempre em dia melhora suas chances de aumentar seu limite')
            value_match = re.match(regex, message.get('ResultDescription'))
            if value_match:
                LOGGER.debug('Cannot increase limit now due to recently created card')
                tomorrow = date.today() + timedelta(days=1)
                enable_day = datetime.strptime(value_match.group(1), '%d/%m/%Y').date()
                days = (enable_day - tomorrow).days
                data = {
                    'days': days
                }
                return UNABLE_TO_INCREASE_LIMIT_RECENT_CREATED_CARD, data

        return None, None

    @staticmethod
    def unable_to_increase_limit_user_only_paid(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug('Checking if is error because increase limit now, user only paid')
        if message.get('ResultDescription'):
            regex = re.compile(r'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                               r'hoje. Você poderá ter um aumento de limite caso pague 4 faturas seguidas em seu '
                               r'valor integral \(sem atrasar, sem pagar o mínimo e etc\). Você já pagou (\d) das '
                               r'4 faturas necessárias para seu aumento de limite!')
            value_match = re.match(regex, message.get('ResultDescription'))
            if value_match:
                LOGGER.debug('Cannot increase limit now, user only paid')
                data = {
                    'invoices_paid': int(value_match.group(1))
                }
                return UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID, data

        return None, None

    @staticmethod
    def unable_to_increase_limit_user_no_paid(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug('Checking if is error because increase limit now, user no paid')
        if message.get('ResultDescription'):
            regex = re.compile(r'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
                               r'hoje. Você poderá ter um aumento de limite caso pague 4 faturas seguidas em seu '
                               r'valor integral \(sem atrasar, sem pagar o mínimo e etc\). A próxima fatura a ser '
                               r'paga será a primeira das 4 faturas necessárias para seu aumento de limite!')
            value_match = re.match(regex, message.get('ResultDescription'))
            if value_match:
                LOGGER.debug('Cannot increase limit now, user no paid')
                data = {
                    'invoices_paid': 0
                }
                return UNABLE_TO_INCREASE_LIMIT_USER_ONLY_PAID, data

        return None, None

    @staticmethod
    def unable_to_increase_limit_ninety_days(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug('Checking if is error because increase limit now, ninety days')
        if message.get('ResultDescription'):
            regex = re.compile(r'Neste momento não conseguimos aumentar seu '
                               r'limite além do que já está disponível hoje.$')
            value_match = re.match(regex, message.get('ResultDescription'))
            if value_match:
                LOGGER.debug('Cannot increase limit now, ninety days')
                data = {
                    'days': 90
                }
                return UNABLE_TO_INCREASE_LIMIT_NINETY_DAYS, data

        return None, None

    @staticmethod
    def unable_to_increase_limit_reached_maximum(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug('Checking if is error because increase limit now, reached the maximum available limit')
        message_prefix = 'Neste momento não conseguimos aumentar seu limite além do que já está disponível '
        if message.get('ResultDescription') and isinstance(message.get('ResultDescription'), str):
            if message.get('ResultDescription').startswith(message_prefix):
                value_match = re.search(r'\b[A-Z]{2,}\b', message.get('ResultDescription'))
                if value_match:
                    LOGGER.debug('Cannot increase limit now, reached the maximum available limit')
                    return UNABLE_TO_INCREASE_LIMIT_REACHED_MAXIMUM, {}

        return None, None

    @staticmethod
    def establishment_does_not_allow_limit_increase(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug('Checking if is error because es tabilishment doest nos allow limit increase')
        if message.get('ResultDescription'):
            regex = re.compile(r'No momento o cartão ([\w ]+) não está avaliando pedidos de aumento de limite.')

            value_match = re.match(regex, message.get('ResultDescription'))
            if value_match:
                LOGGER.debug('Cannot increase limit now, estabilishment doest nos allow limit increase')
                return ESTABLISHMENT_DOES_NOT_ALLOW_LIMIT_INCREASE, {
                    "name": value_match.group(1)
                }

        return None, None

    @staticmethod
    def validate_password_invalid_card(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is invalid card")
        if message.get("Message"):
            regex = re.compile(r"Cartão inválido! Entre em contato com o SAC.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Is invalid card")
                return INVALID_CARD, {}

        return None, None

    @staticmethod
    def validate_password_card_canceled(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is canceled card")
        if message.get("Message"):
            regex = re.compile(r"Cartão cancelado! Entre em contato com o SAC.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Is canceled card")
                return CANCELED_CARD, {}

        return None, None

    @staticmethod
    def validate_password_renew_registration(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is necessary to re-register your password")
        if message.get("Message"):
            regex = re.compile(r"Prezado cliente, é necessário dirigir-se a loja para realizar \(re\)cadastramento "
                               r"de sua senha. Qualquer dúvida em contato com o SAC.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("It is necessary to re-register your password")
                return MUST_RENEW_PASSWORD_REGISTRATION, {}

        return None, None

    @staticmethod
    def unblock_permanent_invalid_too_many_attempts(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is unblock permanent invalid too many attempts")
        if message.get("Message"):
            regex_1 = re.compile(r"Cartão excedeu numero de tentativas.")
            regex_2 = re.compile(r"Dados inválidos, 0 tentativas restantes.")
            regex_3 = re.compile(r"Para realizar desbloqueio deste cartão é necessário "
                                 "que o cliente entre em contato com o nosso serviço de atendimento ao cliente (SAC).")
            if re.match(regex_1, message.get("Message")) or re.match(regex_2, message.get("Message")) \
                    or re.match(regex_3, message.get("Message")):
                LOGGER.debug("Unblock permanent invalid due to too many attempts")
                return UNBLOCK_PERMANENT_TOO_MANY_ATTEMPTS, {}

        return None, None

    @staticmethod
    def unblock_permanent_invalid_one_attempt_left(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is unblock permanent invalid with one attempt left")
        if message.get("Message"):
            regex = re.compile(r"Dados inválidos, 1 tentativa restante")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Unblock permanent invalid, one attempt left")
                return UNBLOCK_PERMANENT_ONE_ATTEMPT, {}

        return None, None

    @staticmethod
    def unblock_permanent_invalid_two_attempts_left(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is unblock permanent invalid with two attempts left")
        if message.get("Message"):
            regex = re.compile(r"Dados inválidos, 2 tentativas restantes")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Unblock permanent invalid, two attempts left")
                return UNBLOCK_PERMANENT_TWO_ATTEMPTS, {}

        return None, None

    @staticmethod
    def unblock_token_invalid_too_many_attempts(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is unblock token invalid too many attempts")
        if message.get("Message"):
            regex = re.compile(r"Você excedeu o número de tentativas, favor entrar em contato com nosso SAC.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Unblock token invalid due to too many attempts")
                return UNBLOCK_TOKEN_TOO_MANY_ATTEMPTS, {}

        return None, None

    @staticmethod
    def unblock_token_invalid_card_data(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is unblock token invalid card data")
        if message.get("Message"):
            regex = re.compile(r"Dados do cartão não encontrado")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Unblock token invalid card data")
                return UNBLOCK_INVALID_DATA_CARD, {}

        return None, None

    @staticmethod
    def ecoinvoice_not_possible(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is in ecoinvoice")
        if message.get("Message"):
            regex = re.compile(r"No momento não foi possível aderir a ecofatura.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Ecoinvoice not possible")
                return ECOINVOICE_NOT_POSSIBLE, {}

        return None, None

    @staticmethod
    def invalid_email(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if the error is in update email")
        if message.get("Message"):
            regex = re.compile(r"O e-mail informado é inválido. Informe um e-mail válido.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Update email not possible")
                return INVALID_EMAIL, {}

        return None, None

    @staticmethod
    def in_use_email(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking email already is used")
        if message.get("Message"):
            regex = re.compile(
                r"O e-mail informado já encontra-se cadastrado em outro CPF, por gentileza informe outro e-mail.")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Update email not possible")
                return EMAIL_IS_ALREADY_IN_USE, {}

        return None, None

    @staticmethod
    def failed_to_change_card_invoice_expire_day(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking for failed to change invoice expire day error")
        if message.get("descricao"):
            regex = re.compile(
                r"Erro na alteração do vencimento. Tente novamente mas tarde")
            if re.match(regex, message.get("descricao")):
                LOGGER.debug("Failed to change card invoice expire day")
                return FAILED_TO_CHANGE_INVOICE_EXPIRE_DAY, {}

        return None, None

    @staticmethod
    def card_not_unblocked(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if error is card not yet unblocked")
        if message.get("Message"):
            regex = re.compile(
                r"ERRO:DESBLOQUEIO NÃO REALIZADO - CLIENTE DEVE CONTATAR O SAC DESCRIÇÃO:Para realizar desbloqueio "
                r"deste cartão é necessário que o cliente entre em contato com o nosso Serviço de Atendimento "
                r"ao Cliente \(SAC\).")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Card still blocked")
                return CARD_NOT_UNBLOCKED, {}

        return None, None

    @staticmethod
    def could_not_change_due_date(message: dict) -> Tuple[Dict, Dict] or Tuple[None, None]:
        LOGGER.debug("Checking if it was possible to change the due date, due to overdue invoice")
        if message.get("Message"):
            regex = re.compile(
                r"Não é possível alterar a data de vencimento pois existe uma fatura em atraso para este associado. ")
            if re.match(regex, message.get("Message")):
                LOGGER.debug("Unable to change due date as there is an overdue invoice for this member")
                return NOT_POSSIBLE_CHANGE_DUE_DATE, {}

        return None, None
