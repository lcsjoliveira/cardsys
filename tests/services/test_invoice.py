import pytest
import unittest

from services.invoices import InvoicesService

from tests.fixtures.invoice_fixture import DMCARD_INVOICES_RESPONSE, DMCARD_INVOICES_RESPONSE_PARSED
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError


class TestInvoiceLegacyService(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        """ Injection of mock """
        self.mocker = mocker

    def test_invoice_legacy_successfully(self):
        self.mocker.patch.object(
            Requests,
            'get',
            return_value=DMCARD_INVOICES_RESPONSE
        )
        result = InvoicesService().get_invoices(
            card_id='8036014:9984008',
            tax_id='86847816007'
        )
        assert result == DMCARD_INVOICES_RESPONSE_PARSED

    def test_invoice_legacy_failure_request_error(self):
        self.mocker.patch.object(
            Requests,
            'get',
            side_effect=RequestError(
                code='404',
                body=''
            )
        )
        with self.assertRaises(RequestError):
            InvoicesService().get_invoices(
                card_id='8036014:9984008',
                tax_id='86847816007'
            )

    def test_invoice_legacy_failure_data_error(self):
        self.mocker.patch.object(
            Requests,
            'get',
            return_value=[{}]
        )
        with self.assertRaises(RequestError):
            InvoicesService().get_invoices(
                card_id='8036014:9984008',
                tax_id='86847816007'
            )
