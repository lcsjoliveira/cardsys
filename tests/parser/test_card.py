import unittest

import pytest

from tests.fixtures.card_service_fixture import (
    CARD_LIST_CLIENT_Q_100,
    CARD_LIST_CLIENT_Q_102,
    CARD_LIST_CLIENT_Q_103,
    CARD_LIST_CLIENT_B,
    CARD_LIST_CLIENT_L,
    CARD_LIST_OTHER_CLIENTS
)
from parser.card import CardParser


class CardParserTest(unittest.TestCase):

    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_dmcard_parser_client_q_100_has_status_temporary_block(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_Q_100
        )

        assert cards[0]["status"] == "temporary_block"

    def test_dmcard_parser_client_q_102_has_status_temporary_block(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_Q_102
        )

        assert cards[0]["status"] == "temporary_block"

    def test_dmcard_parser_client_q_103_has_status_inactive(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_Q_103
        )

        assert cards[0]["status"] == "inactive"

    def test_dmcard_parser_client_b_has_status_blocked(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_B
        )

        assert cards[0]["status"] == "blocked"

    def test_dmcard_parser_client_l_has_status_active(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_L
        )

        assert cards[0]["status"] == "active"

    def test_dmcard_parser_other_clients_should_be_removed(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_OTHER_CLIENTS
        )

        assert cards == []

    def test_get_closing_invoice_date_30(self):
        card_parser = CardParser()

        closing_invoice_date = card_parser.get_closing_invoice_date(
            better_shop_day=1
        )
        assert closing_invoice_date == 30

    def test_get_closing_invoice_date_25(self):
        card_parser = CardParser()

        closing_invoice_date = card_parser.get_closing_invoice_date(
            better_shop_day=26
        )
        assert closing_invoice_date == 25

    def test_get_expiration_date_15(self):
        card_parser = CardParser()

        closing_invoice_date = card_parser.get_expiration_date(
            better_shop_day=1
        )
        assert closing_invoice_date == 15

    def test_get_expiration_date_10(self):
        card_parser = CardParser()

        closing_invoice_date = card_parser.get_expiration_date(
            better_shop_day=26
        )
        assert closing_invoice_date == 10
