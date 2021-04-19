import unittest
from datetime import datetime

import pytest
from parsers.dm_parser import DMCardParser
from parsers.dmcard.error import ErrorMessage
from utils.system_messages import CANNOT_CHANGE_CARD_INVOICE_EXPIRATION


class DMCardParserTest(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_is_editable_now_6_00(self):
        datetime_str = '24/03/2021 06:00:00'
        result = DMCardParser().is_editable_now(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is False

    def test_is_editable_now_3_00(self):
        datetime_str = '24/03/2021 03:00:00'
        result = DMCardParser().is_editable_now(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is False

    def test_is_editable_now_0_00(self):
        datetime_str = '24/03/2021 00:00:00'
        result = DMCardParser().is_editable_now(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is False

    def test_is_editable_now_6_00_01(self):
        datetime_str = '24/03/2021 06:00:01'
        result = DMCardParser().is_editable_now(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is True

    def test_is_editable_now_15_00(self):
        datetime_str = '24/03/2021 15:00:00'
        result = DMCardParser().is_editable_now(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is True

    def test_is_editable_now_23_59_59(self):
        datetime_str = '24/03/2021 23:59:59'
        result = DMCardParser().is_editable_now(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is True

    def test_cannot_change_expire_invoice_due_recent_changes(self):
        message = {
            "Message": 'Seu vencimento já foi alterado recentemente. Você poderá alterar novamente a partir do dia '
                       '25/09/2021 '
        }
        messages, data = ErrorMessage().cannot_change_expire_invoice_due_recent_changes(
            message=message
        )
        assert messages == CANNOT_CHANGE_CARD_INVOICE_EXPIRATION
        assert data == {'expiration_date': '25/09/2021'}
