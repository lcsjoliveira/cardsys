import unittest
from datetime import datetime, timedelta

import pytest

from parsers.dmcard.dmcard_legacy import DMCardLegacyParser
from tests.fixtures.invoice_legacy_fixture import TRANSACTIONS_INPUT, TRANSACTIONS_OUTPUT


class DMCardLegacyParserTest(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_transactions_parser(self):
        transactions = DMCardLegacyParser().transactions_parser(
            transactions=TRANSACTIONS_INPUT
        )

        assert transactions == TRANSACTIONS_OUTPUT

    def test_sanitize_digitable(self):
        digitable = DMCardLegacyParser().sanitize_digitable(
            digitable='23793.37302 90012.681640 19000.106500 8 00000000000000'
        )

        assert digitable == '23793373029001268164019000106500800000000000000'

    def test_format_date(self):
        date = DMCardLegacyParser().format_date(
            date='2021-01-21T04:00:22-03:00'
        )

        assert date == '21/01/2021'

    def test_sign_to_type_d(self):
        type_ = DMCardLegacyParser().sign_to_type(
            sign='-'
        )

        assert type_ == 'd'

    def test_sign_to_type_c(self):
        type_ = DMCardLegacyParser().sign_to_type(
            sign='+'
        )

        assert type_ == 'c'

    def test_get_status_open(self):
        status = DMCardLegacyParser().get_status(
            status='A',
            paid=100.00,
            minimum=20.00,
            due_date=datetime.strftime(datetime.now(), '%d/%m/%Y')
        )

        assert status == 'open'

    def test_get_status_paid(self):
        status = DMCardLegacyParser().get_status(
            status='S',
            paid=100.00,
            minimum=20.00,
            due_date=datetime.strftime(datetime.now(), '%d/%m/%Y')
        )

        assert status == 'paid'

    def test_get_status_overdue(self):
        status = DMCardLegacyParser().get_status(
            status='S',
            paid=100.00,
            minimum=120.00,
            due_date=datetime.strftime(datetime.now() - timedelta(days=70), '%d/%m/%Y')
        )

        assert status == 'overdue'

    def test_get_status_closed(self):
        status = DMCardLegacyParser().get_status(
            status='S',
            paid=100.00,
            minimum=120.00,
            due_date=datetime.strftime(datetime.now(), '%d/%m/%Y')
        )

        assert status == 'closed'

    def test_get_closing_invoice_date(self):
        result = DMCardLegacyParser().get_closing_invoice_date(
            due_date='18/03/2021',
            days=15
        )
        assert result == '03/03/2021'
