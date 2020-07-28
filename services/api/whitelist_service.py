from settings import WHITE_LIST


class WhiteListService:
    """
    Service to act on whitelist
    """

    def tax_id_in_whitelist(self, tax_id: str) -> bool:
        """
        Verify if tax_id is in whitelist

        Args:
            tax_id (str): user tax_id

        Returns:
            bool: True if is in whitelist, False if is not
        """
        if not WHITE_LIST:
            return False

        if WHITE_LIST:
            for whitelist_tax_id in WHITE_LIST:
                if tax_id == whitelist_tax_id['tax_id']:
                    return True

        return False
