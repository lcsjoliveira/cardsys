import logging
import re
from datetime import datetime
from operator import itemgetter
from typing import List, Dict

from exceptions.card import InvalidCardStatusException
from utils.system_messages import (
    TEMPORARY_PASSWORD_ALREADY_SENT,
    TEMPORARY_PASSWORD_SUCCESSFULLY_SENT
)

TEMPORARY_BLOCK = "temporary_block"
BLOCKED = "blocked"
ACTIVE = "active"
LEGAL_CARD_STATUS = 'legal'
AUDITION_CARD_STATUS = 'audit'
BLOCKED_CLIENT = 'blocked_client'
CANCELED_CARD_STATUS = 'canceled'
OVERDUE_ALERT = 'overdue_alert'
LIMIT_ALERT = 'limit_alert'
SECURITY_LOCK = 'security_lock'
HIDDEN_CARD_NUMBER = '**** **** **** ****'
CLIENT_BLOCKED_REASONS_CODE = {
    TEMPORARY_BLOCK: [100, 102],
    OVERDUE_ALERT: [2, 4, 5],
    LIMIT_ALERT: [3],
    SECURITY_LOCK: [6, 16, 17, 18, 19, 20]
}

CARD_STATUS_TO_HIDE = [CANCELED_CARD_STATUS]

JUDICIAL_CLIENT_STATUS = 'J'
BLOCKED_CLIENT_STATUS = 'Q'
AUDITION_CLIENT_STATUS = 'U'
CANCELED_CLIENT_STATUS = 'C'

LOGGER = logging.getLogger('sLogger')


class CardParser:

    def cards_list(self, card_list: List[Dict]) -> List[Dict]:
        cards_parsed = []

        for card in card_list:
            try:
                card_parsed = self.__card_from_dmcard_to_response(card)
                if card_parsed.get('status') in CARD_STATUS_TO_HIDE:
                    LOGGER.debug(f"Card status is {card_parsed.get('status')}, omitting it from list")
                else:
                    cards_parsed.append(card_parsed)
            except InvalidCardStatusException:
                LOGGER.debug("Card discarded")

        if len(cards_parsed) > 1:
            cards_parsed = self.__ordered_cards(cards_parsed)
            cards_parsed = self.__drop_duplicated_cards(cards_parsed)
            return cards_parsed
        return cards_parsed

    def __drop_duplicated_cards(self, cards_parsed: List[Dict]) -> List[Dict]:
        cards_to_remove_ids = []
        for card in cards_parsed:
            for card_to_compare in cards_parsed:
                card_to_remove = None
                if card['company_id'] == card_to_compare['company_id'] and card['id'] != card_to_compare['id']:
                    if card.get('is_provisional'):
                        card_to_remove = card_to_compare.get('id')
                    elif card.get('status') is not ACTIVE:
                        card_to_remove = card.get('id')

                    if card_to_remove:
                        cards_to_remove_ids.append(card_to_remove)

        return [card for card in cards_parsed if card['id'] not in cards_to_remove_ids]

    def __ordered_cards(self, cards_parsed: List[Dict]) -> List[Dict]:
        status_active_used_limit = sorted(
            [c for c in cards_parsed if c.get('status') == ACTIVE and c.get('used_limit') != 0],
            key=lambda k: (k['card_type'], -k['used_limit'])
        )
        status_active_not_used_limit = sorted(
            [c for c in cards_parsed if c.get('status') == ACTIVE and c.get('used_limit') == 0],
            key=itemgetter('card_type')
        )
        status_blocked = sorted(
            [c for c in cards_parsed if c.get('status') == BLOCKED],
            key=itemgetter('card_type')
        )
        not_active = sorted(
            [c for c in cards_parsed if c.get('status') not in {ACTIVE, BLOCKED}],
            key=itemgetter('used_limit'), reverse=True
        )
        return status_active_used_limit + status_active_not_used_limit + status_blocked + not_active

    def change_password_card(self, payload: dict, card_end: str) -> dict:
        return {
            'newPassword': payload.get('new_password'),
            'password': payload.get('current_password'),
            'cardEnd': card_end
        }

    def card_id_to_response(self, card_id: str) -> str:
        return card_id.replace(':', '_')

    def __card_from_dmcard_to_response(self, card: dict) -> dict:
        """
        Raises:
            InvalidCardStatusException - raise if status is not valid
        """
        LOGGER.debug('Response to from card dmcard')

        status = self.__get_status(card)
        card_number = self.__hide_number_when_blocked(status, card)
        return {
            "id": self.card_id_to_response(card.get("id")),
            "card": card_number,
            "password_created": card.get("password_created"),
            "created_at": card.get("created_at"),
            "better_shop_day": card.get("better_shop_day"),
            "total_limit": card.get("total_limit"),
            "used_limit": card.get("used_limit"),
            "company_id": card.get("company_id"),
            "company_name": card.get("company_name"),
            "status": status,
            "card_type": card.get("card_type"),
            "provisional_card_link": card.get("provisional_card_link"),
            "is_provisional": card.get("is_provisional"),
            "is_expired": self.__is_expired(
                expiration_date=card.get("expiration_date"),
                provisional=card.get("is_provisional")
            ),
            "closing_invoice_date": card.get("closing_invoice_date"),
            "invoice_expiration_date": card.get("invoice_expiration_date"),
            "expiration_date": self.__get_expiration_date(card.get("expiration_date"))
        }

    def __get_expiration_date(self, expiration_date: str) -> str:
        if len(expiration_date) == 4:
            formated_date = datetime.strptime(expiration_date, '%m%y')
            return formated_date.strftime('%m/%y')
        elif len(expiration_date) == 6:
            formated_date = datetime.strptime(expiration_date, '%d%m%y')
            return formated_date.strftime('%d/%m/%y')

    @staticmethod
    def __get_status(card: dict) -> str:
        """
        Raises:
            InvalidCardStatusException - raise if status is not valid
        """
        client_status = card["client_status"]
        client_status_reason = card["client_status_reason"]
        status = card["status"]

        parsed_status = None

        if client_status == JUDICIAL_CLIENT_STATUS:
            LOGGER.info('Client with judicial restriction')
            parsed_status = LEGAL_CARD_STATUS

        elif client_status == AUDITION_CLIENT_STATUS:
            LOGGER.info('Client with audition restriction')
            parsed_status = AUDITION_CARD_STATUS

        elif client_status == CANCELED_CLIENT_STATUS:
            LOGGER.info('Client is canceled')
            parsed_status = CANCELED_CARD_STATUS

        elif client_status == BLOCKED_CLIENT_STATUS:
            LOGGER.info('Client blocked')
            if client_status_reason in CLIENT_BLOCKED_REASONS_CODE[TEMPORARY_BLOCK]:
                LOGGER.debug('Temporary block')
                parsed_status = TEMPORARY_BLOCK
            elif client_status_reason in CLIENT_BLOCKED_REASONS_CODE[OVERDUE_ALERT]:
                LOGGER.debug('Overdue alert')
                parsed_status = OVERDUE_ALERT
            elif client_status_reason in CLIENT_BLOCKED_REASONS_CODE[LIMIT_ALERT]:
                LOGGER.debug('Limit alert')
                parsed_status = LIMIT_ALERT
            elif client_status_reason in CLIENT_BLOCKED_REASONS_CODE[SECURITY_LOCK]:
                LOGGER.debug('security_lock')
                parsed_status = SECURITY_LOCK
            else:
                LOGGER.debug('Blocked with no reason handle')
                parsed_status = BLOCKED_CLIENT

        else:
            if status == "B":
                parsed_status = BLOCKED
            elif status == "L":
                parsed_status = ACTIVE

        if not parsed_status:
            raise InvalidCardStatusException

        return parsed_status

    def __is_expired(self, expiration_date: str, provisional: bool) -> bool:
        if not provisional:
            return False
        expiration_date = datetime.strptime(expiration_date, '%d%m%y')
        return expiration_date.date() < datetime.now().date()

    def card_temporary_password(self, payload: dict) -> dict:
        return {
            'cardEnd': payload.get('card_end'),
            'tipo': payload.get('type').upper()[0]
        }

    def message_card_temporary_password(self, response: bool) -> dict:
        if not response:
            return TEMPORARY_PASSWORD_ALREADY_SENT
        return TEMPORARY_PASSWORD_SUCCESSFULLY_SENT

    def increase_limit(self, response: dict) -> dict:
        message = response.get('ResultDescription')
        value = re.findall(r'\d+', message)
        return {'value': float('.'.join(value))}

    def get_details(self, response: dict, contact: dict) -> dict:
        return {
            'ecoinvoice': {
                'digital_company': response.get('always_bill_by_email'),
                'active': response.get('bill_by_email_active')
            },
            'blocked_password': response.get('blocked_password'),
            'contact': contact
        }

    @staticmethod
    def __hide_number_when_blocked(status: str, card: dict):
        card_number = card.get("card")
        if status == BLOCKED:
            card_number = HIDDEN_CARD_NUMBER
        return card_number
