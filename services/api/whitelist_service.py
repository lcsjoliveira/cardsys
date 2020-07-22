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
        if WHITE_LIST:
            white_list_content = WHITE_LIST.get('data')
            for whitelist_tax_id in white_list_content:
                if tax_id == whitelist_tax_id['tax_id']:
                    return True

        return False
