import pytest
import unittest

from parsers.dm_parser import DMCardParser
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

from services.invoice_expiration_card import InvoiceExpirationService
from tests.fixtures.invoice_expiration_fixture import (
    INVOICE_EXPIRATION_DMCARD,
    INVOICE_EXPIRATION
)


class TestInvoiceExpirationService(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        """ Injection of mock """
        self.mocker = mocker

    def test_invoice_expiration_successfully(self):
        self.mocker.patch.object(
            Requests,
            'get',
            return_value=INVOICE_EXPIRATION_DMCARD
        )
        self.mocker.patch.object(
            DMCardParser,
            'is_editable_now',
            return_value=True
        )
        result = InvoiceExpirationService.invoice_expiration_day(
            card_id='1290543:4533548',
            tax_id='73178504036'
        )
        assert result == INVOICE_EXPIRATION

    def test_invoice_expiration_failure_request_error(self):
        self.mocker.patch.object(
            Requests,
            'get',
            side_effect=RequestError(
                code='404',
                body=''
            )
        )
        with self.assertRaises(RequestError):
            InvoiceExpirationService.invoice_expiration_day(
                card_id='8036014:9984008',
                tax_id='73178504036'
            )
