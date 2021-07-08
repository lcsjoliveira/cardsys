import unittest

from parsers.card import (
    CardParser,
    LEGAL_CARD_STATUS,
    AUDITION_CARD_STATUS
)
from tests.fixtures.card_parser_fixture import CARD_LIST, ORDERED_RESULT
from tests.fixtures.card_service_fixture import (
    CARD_LIST_CLIENT_Q_100,
    CARD_LIST_CLIENT_Q_102,
    CARD_LIST_CLIENT_Q_103,
    CARD_LIST_CLIENT_B,
    CARD_LIST_CLIENT_L,
    CARD_LIST_CLIENT_U,
    CARD_LIST_CLIENT_J,
    CARD_LIST_OTHER_CLIENTS,
    CARD_LIST_CLIENT_Q,
    CARD_LIST_CLIENT_C,
    DETAILS_EXPECTED
)


class CardParserTest(unittest.TestCase):  # pylint: disable=R0904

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

    def test_dmcard_parser_client_u_has_status_audit(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_U
        )

        self.assertEqual(cards[0]["status"], AUDITION_CARD_STATUS)

    def test_dmcard_parser_client_j_has_status_judicial(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_J
        )

        self.assertEqual(cards[0]["status"], LEGAL_CARD_STATUS)

    def test_dmcard_parser_client_b_has_status_blocked(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_B
        )
        assert cards[0]["status"] == "blocked"

    def test_dmcard_parser_client_c_has_no_cards_listed(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_C
        )

        assert cards == []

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

    def test_card_blocked_without_identifying_the_reason(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_Q

        )

        assert cards[0]["status"] == 'blocked_client'

    def test_cards_list_order(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST

        )

        assert cards == ORDERED_RESULT

    def test_temporary_password_sms(self):
        payload = {'card_end': '6520', 'type': 'sms'}
        result = CardParser().card_temporary_password(
            payload=payload
        )
        assert result == {'cardEnd': '6520', 'tipo': 'S'}

    def test_temporary_password_email(self):
        payload = {'card_end': '6520', 'type': 'email'}
        result = CardParser().card_temporary_password(
            payload=payload
        )
        assert result == {'cardEnd': '6520', 'tipo': 'E'}

    def test_card_id_to_response(self):
        card_id = "3700551:6806574"

        card_parser = CardParser()
        card_id_parsed = card_parser.card_id_to_response(card_id=card_id)
        assert card_id_parsed == "3700551_6806574"

    def test_increase_limit(self):
        response = {
            'ResultCode': 1,
            'ResultStatus': True,
            'ResultDescription': 'Parabéns! O aumento de limite do seu cartão foi aprovado e você recebeu um acréscimo'
                                 ' de R$200,00 para realizar suas compras. \nAproveite!'
        }
        result = CardParser().increase_limit(response=response)
        assert result == {'value': 200.0}

    def test_card_has_invoice_expiration_date(self):
        card_parser = CardParser()

        cards = card_parser.cards_list(
            card_list=CARD_LIST_CLIENT_Q_103
        )

        assert cards[0]["invoice_expiration_date"] == "11/06"
        assert cards[0]["closing_invoice_date"] == "27/05"

    def test_get_details(self):
        card_parser = CardParser()
        details = card_parser.get_details(
            response={
                'always_bill_by_email': False,
                'bill_by_email_active': True,
                'blocked_password': False
            },
            contact={
                'phone': '2799*****97',
                'email': 'and************@gm***.com'
            }
        )
        print(details)
        print("aaaaaaaaaaaa")
        print(DETAILS_EXPECTED)
        assert details == DETAILS_EXPECTED
