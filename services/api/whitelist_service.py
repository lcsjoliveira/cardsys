import logging

import settings

LOGGER = logging.getLogger('sLogger')


class WhiteListService:
    """
    Service to act on whitelist
    """

    @staticmethod
    def tax_id_in_whitelist(tax_id: str) -> bool:
        """
        Verify if tax_id is in whitelist

        Args:
            tax_id (str): user tax_id

        Returns:
            bool: True if is in whitelist, False if is not
        """
        LOGGER.debug("checking if tax id is in whitelist")

        for whitelist_tax_id in settings.WHITE_LIST:
            if tax_id == whitelist_tax_id['tax_id']:
                LOGGER.debug("detected tax id in whitelist")
                return True

        LOGGER.debug("tax id not detected in whitelist")
        return False
