import pytest
import unittest

from services.invoice_legacy import InvoiceLegacyService

from tests.fixtures.invoice_legacy_fixture import INVOICES_RESPONSE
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
            'post',
            return_value=INVOICES_RESPONSE
        )
        result = InvoiceLegacyService().get_invoices_legacy(
            card_id='8036014:9984008'
        )
        assert result[0].get('status') == 'open'
        assert result[1].get('status') == 'paid'
        assert result[2].get('status') == 'paid'
        assert result[0].get('due_date') == '28/03/2021'
        assert result[1].get('due_date') == '28/01/2021'
        assert result[2].get('due_date') == '28/12/2020'
        assert result[0].get('digitable') == '23793373029001268164019000106500800000000000191'
        assert result[1].get('digitable') == '23793373029001268164019000106500800000000000000'
        assert result[2].get('digitable') == '23793373029001268164019000106500800000000000192'
        assert len(result[0].get('transactions')) == 5
        assert len(result[1].get('transactions')) == 5
        assert len(result[2].get('transactions')) == 4

    def test_invoice_legacy_failure_request_error(self):
        self.mocker.patch.object(
            Requests,
            'post',
            side_effect=RequestError(
                code='404',
                body=''
            )
        )
        with self.assertRaises(RequestError):
            InvoiceLegacyService().get_invoices_legacy(
                card_id='8036014:9984008'
            )

    def test_invoice_legacy_failure_data_error(self):
        self.mocker.patch.object(
            Requests,
            'post',
            return_value=[{}]
        )
        with self.assertRaises(RequestError):
            InvoiceLegacyService().get_invoices_legacy(
                card_id='8036014:9984008'
            )
