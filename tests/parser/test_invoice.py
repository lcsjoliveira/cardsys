import pytest
import unittest
from datetime import datetime, timedelta

from parsers.dmcard.dmcard_invoices import DMCardInvoicesParser
from tests.fixtures.invoice_fixture import (
    DMCARD_TRANSACTIONS,
    DMCARD_TRANSACTIONS_PARSED,
    DMCARD_INVOICES_RESPONSE_REVOLVED,
    EXPECTED_INVOICES_REVOLVED_RESULT,
    FAKE_INVOICE,
    DMCARD_INVOICES_RESPONSE_PARSED,
    CARD
)


class DMCardInvoiceParserTest(unittest.TestCase):  # pylint: disable=R0904
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_transactions_parser(self):
        transactions = DMCardInvoicesParser().transactions_parser(
            transactions=DMCARD_TRANSACTIONS, card_number=CARD.get('card')
        )

        assert transactions == DMCARD_TRANSACTIONS_PARSED

    def test_sanitize_digitable(self):
        digitable = DMCardInvoicesParser().sanitize_digitable(
            digitable='23793.37302 90012.681640 19000.106500 8 00000000000000'
        )

        assert digitable == '23793373029001268164019000106500800000000000000'

    def test_sanitize_digitable_failure_return_none(self):
        digitable = DMCardInvoicesParser().sanitize_digitable(digitable=None)
        self.assertEqual(digitable, '')

    def test_due_date(self):
        date = DMCardInvoicesParser().format_due_date(
            date='2021-01-21T04:00:22'
        )

        assert date == '21/01/2021'

    def test_get_status_open(self):
        status = DMCardInvoicesParser().get_status(
            status='A',
            paid=100.00,
            minimum=20.00,
            due_date=datetime.strftime(datetime.now(), '%d/%m/%Y')
        )

        assert status == 'open'

    def test_get_status_paid(self):
        status = DMCardInvoicesParser().get_status(
            status='S',
            paid=100.00,
            minimum=20.00,
            due_date=datetime.strftime(datetime.now(), '%d/%m/%Y')
        )

        assert status == 'paid'

    def test_get_status_overdue(self):
        status = DMCardInvoicesParser().get_status(
            status='S',
            paid=100.00,
            minimum=120.00,
            due_date=datetime.strftime(datetime.now() - timedelta(days=70), '%d/%m/%Y')
        )

        assert status == 'overdue'

    def test_get_status_closed(self):
        status = DMCardInvoicesParser().get_status(
            status='S',
            paid=100.00,
            minimum=120.00,
            due_date=datetime.strftime(datetime.now(), '%d/%m/%Y')
        )

        assert status == 'closed'

    def test_get_closing_invoice_date(self):
        result = DMCardInvoicesParser().get_closing_invoice_date(
            due_date='18/03/2021',
            days=15
        )
        assert result == '03/03/2021'

    def test_invoices_parser_with_revolved_invoice(self):
        data = DMCardInvoicesParser().invoices_parser(
            invoices=DMCARD_INVOICES_RESPONSE_REVOLVED, card=CARD
        )

        assert data == EXPECTED_INVOICES_REVOLVED_RESULT

    def test_invoices_parser_with_no_invoices(self):
        data = DMCardInvoicesParser().invoices_parser(
            invoices=[], card=CARD
        )
        assert data == []

    def test_get_fake_invoice(self):
        fake_invoice = DMCardInvoicesParser().get_fake_invoice(
            date='05/2017'
        )
        assert fake_invoice == FAKE_INVOICE

    def test_find_invoice_parsed_successfully(self):
        data = DMCardInvoicesParser().find_invoice_parsed(
            date='09/2020',
            invoices_parsed=DMCARD_INVOICES_RESPONSE_PARSED
        )
        assert data == [DMCARD_INVOICES_RESPONSE_PARSED[-1]]

    def test_find_invoice_parsed_not_found(self):
        data = DMCardInvoicesParser().find_invoice_parsed(
            date='05/2017',
            invoices_parsed=DMCARD_INVOICES_RESPONSE_PARSED
        )
        assert data == []
