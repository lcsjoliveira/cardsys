from utilslib.connections.base_request import Requests
from exceptions.card import RetrieveCardFailedException

import settings


class DmCardConnection(Requests):

    def get_cards(self, tax_id: str) -> list:
        """
        Raises:
            RetrieveCardFailedException: raise if external call fails or tax_id retrieved from token is invalid
        """
        try:
            response = self.get(
                url=f'{settings.DM_CARD_API_URL}/associados/{tax_id}/cartoes'
            )

            return response
        except Exception:
            raise RetrieveCardFailedException
