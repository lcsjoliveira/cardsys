import pytest
import unittest
from datetime import datetime, timedelta

from parsers.dmcard.dmcard_invoices import DMCardInvoicesParser
from tests.fixtures.invoice_fixture import (
    DMCARD_TRANSACTIONS,
    DMCARD_TRANSACTIONS_PARSED,
    DMCARD_INVOICES_RESPONSE_REVOLVED,
    EXPECTED_RESULT
)


class DMCardLegacyParserTest(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_transactions_parser(self):
        transactions = DMCardInvoicesParser().transactions_parser(
            transactions=DMCARD_TRANSACTIONS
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

    def test_format_date(self):
        date = DMCardInvoicesParser().format_date(
            date='2021-01-21T04:00:22-03:00'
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

    def test_invoices_parser(self):
        result = DMCardInvoicesParser().invoices_parser(
            invoices=DMCARD_INVOICES_RESPONSE_REVOLVED
        )
        assert result == EXPECTED_RESULT
