"""Module representation to external card service"""

from utilslib.base_request import External
import settings


class CardService(External):
    """Class service to external card service"""

    def __init__(self):
        super().__init__()

    def get_customer_cards_by_tax_id(self, tax_id: str) -> list:
        """try to get customer's cards

        Arguments:
            tax_id {str} -- customer tax id to retr

        Raises:
            RetrieveCardFailedException: raise if external call fails or tax_id retrieved from token is invalid

        Returns:
            list -- list of cards
        """

        try:
            if not type(tax_id) is str or not str.isdigit(tax_id):
                raise RetrieveCardFailedException
            response =  self.complexity_general_request(
                link_target=f'{settings.DM_CARD_HOST}/{settings.DM_CARD_CONTEXT}/{settings.DM_CARD_VERSION}/associados/{tax_id}/cartoes',
                http_verb='get'
            )
            
            return response
        except Exception as Ex:
            raise RetrieveCardFailedException

class RetrieveCardFailedException(Exception):
        """Raised when failed to communicate to card service external API"""
