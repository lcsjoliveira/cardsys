import unittest
from datetime import datetime

import pytest
from parsers.dm_parser import DMCardParser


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
