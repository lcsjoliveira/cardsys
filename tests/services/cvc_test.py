import pytest
import unittest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

from services.cvc_card import CVCCardService
from tests.fixtures.cvc_fixture import CVC_DMCARD, CVC, CVC_DMCARD_ERROR


class TestCVCCardService(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        """ Injection of mock """
        self.mocker = mocker

    def test_cvc_successfully(self):
        self.mocker.patch.object(
            Requests,
            'post',
            return_value=CVC_DMCARD
        )
        result = CVCCardService.cvc_card(card_id='1290543:4533548', tax_id='00000000191')
        assert result == CVC

    def test_cvc_failure_request_error(self):
        self.mocker.patch.object(
            Requests,
            'post',
            side_effect=RequestError(
                code='404',
                body=''
            )
        )
        with self.assertRaises(RequestError):
            CVCCardService.cvc_card(
                card_id='8036014:9984008',
                tax_id='00000000191'
            )

    def test_cvc_failure_data_error(self):
        self.mocker.patch.object(
            Requests,
            'post',
            return_value=CVC_DMCARD_ERROR
        )
        with self.assertRaises(RequestError):
            CVCCardService.cvc_card(
                card_id='8036014:9984008',
                tax_id='00000000191'
            )
