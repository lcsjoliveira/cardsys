import unittest

from parsers.card import CardParser
from tests.fixtures.card_service_fixture import CARD_CLIENT_Q


def card_list_client_q_status_builder(status_codes: list) -> list:
    return [{
        **CARD_CLIENT_Q,
        'client_status_reason': status_code
    } for status_code in status_codes]


class CardParserStatusTest(unittest.TestCase):  # pylint: disable=R0904

    def test_card_parser_status_codes_to_temporary_block(self):
        temporary_block_status_codes = [100, 102]
        card_list = card_list_client_q_status_builder(
            temporary_block_status_codes)
        card_parser = CardParser()

        card_list_parsed = card_parser.cards_list(card_list)

        assert all(
            card['status'] == 'temporary_block' for card in card_list_parsed)

    def test_card_parser_status_codes_to_overdue_alert(self):
        overdue_alert_status_codes = [2, 4, 5]
        card_list = card_list_client_q_status_builder(
            overdue_alert_status_codes)
        card_parser = CardParser()

        card_list_parsed = card_parser.cards_list(card_list)

        assert all(
            card['status'] == 'overdue_alert' for card in card_list_parsed)

    def test_card_parser_status_codes_to_limit_alert(self):
        limit_alert_status_codes = [3]
        card_list = card_list_client_q_status_builder(
            limit_alert_status_codes)
        card_parser = CardParser()

        card_list_parsed = card_parser.cards_list(card_list)

        assert all(
            card['status'] == 'limit_alert' for card in card_list_parsed)

    def test_card_parser_status_codes_to_security_lock(self):
        security_locks_status_codes = [6, 16, 17, 18, 19, 20]
        card_list = card_list_client_q_status_builder(
            security_locks_status_codes)
        card_parser = CardParser()

        card_list_parsed = card_parser.cards_list(card_list)

        assert all(
            card['status'] == 'security_lock' for card in card_list_parsed)
