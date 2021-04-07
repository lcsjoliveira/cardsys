import unittest

from parsers.dm_parser import DMCardParser


class DMParserTest(unittest.TestCase):

    def test_card_id_to_dmcard(self):
        card_id = "3700551_6806574"

        card_parser = DMCardParser()
        card_id_parsed = card_parser.card_id_to_dmcard(card_id=card_id)
        assert card_id_parsed == "3700551%3A6806574"
