import pytest
import unittest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

from services.block_unblock_card import BlockUnblockCardService


class TestBlockUnblockCardService(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        """ Injection of mock """
        self.mocker = mocker

    def test_block_card_successfully(self):
        self.mocker.patch.object(
            Requests,
            'put',
            return_value=None
        )
        result = BlockUnblockCardService.block_card(
            tax_id='00000000191',
            card_id='1290543:4533548'
        )
        assert result is True

    def test_block_card_failure(self):
        self.mocker.patch.object(
            Requests,
            'put',
            side_effect=RequestError(
                code='400',
                body=''
            )
        )
        with self.assertRaises(RequestError):
            BlockUnblockCardService.block_card(
                tax_id='00000000191',
                card_id='8036014:9984008'
            )

    def test_unblock_card_successfully(self):
        self.mocker.patch.object(
            Requests,
            'put',
            return_value=None
        )
        result = BlockUnblockCardService.unblock_card(
            tax_id='00000000191',
            card_id='4533548:1290543'
        )
        assert result is True

    def test_unblock_card_failure(self):
        self.mocker.patch.object(
            Requests,
            'put',
            side_effect=RequestError(
                code='400',
                body=''
            )
        )
        with self.assertRaises(RequestError):
            BlockUnblockCardService.unblock_card(
                tax_id='00000000191',
                card_id='5622009:2182091'
            )
