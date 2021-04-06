import unittest

import pytest

from parsers.dmcard.dmcard_contact import DMCardContactParser
from tests.fixtures.card_contact_fixture import (
    DMCARD_ASSOCIATED_RESPONSE,
    DMCARD_ASSOCIATED_RESPONSE_PARSED
)


class DMCardContactParserTest(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixture(self, mocker):
        self.mocker = mocker

    def test_masked_phone(self):
        phone = '27995240397'
        masked_phone = DMCardContactParser().masked_phone(
            phone=phone
        )
        assert masked_phone == '2799*****97'
        assert len(masked_phone) == len(phone)

    def test_masked_email(self):
        email = 'andressamoraisbia@gmail.com'
        masked_email = DMCardContactParser().masked_email(
            email=email
        )
        assert masked_email == 'and**************@gm***.com'
        assert len(masked_email) == len(email)

    def test_card_contact(self):
        result = DMCardContactParser().card_contact(
            associated=DMCARD_ASSOCIATED_RESPONSE
        )
        assert result == DMCARD_ASSOCIATED_RESPONSE_PARSED
