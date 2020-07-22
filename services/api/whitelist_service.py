from settings import WHITE_LIST

class WhiteListService:
    def tax_id_in_whitelist(self, tax_id: str) -> bool:
        if WHITE_LIST:
            for whitelist_tax_id in WHITE_LIST.get('data'):
                if tax_id == whitelist_tax_id:
                    return True
            
        return False       