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
            'post',
            return_value={}
        )
        result = BlockUnblockCardService.block_card(card_id='1290543:4533548')
        assert result is True

    def test_block_card_failure(self):
        self.mocker.patch.object(
            Requests,
            'post',
            side_effect=RequestError(
                code='400',
                body='O id da conta é inválido: 8036014:9984008'
            )
        )
        with self.assertRaises(RequestError):
            BlockUnblockCardService.block_card(
                card_id='8036014:9984008'
            )

    def test_unblock_card_successfully(self):
        self.mocker.patch.object(
            Requests,
            'delete',
            return_value={}
        )
        result = BlockUnblockCardService.unblock_card(card_id='4533548:1290543')
        assert result is True

    def test_unblock_card_failure(self):
        self.mocker.patch.object(
            Requests,
            'delete',
            side_effect=RequestError(
                code='400',
                body='O id da conta é inválido: 5622009:2182091'
            )
        )
        with self.assertRaises(RequestError):
            BlockUnblockCardService.unblock_card(
                card_id='5622009:2182091'
            )
