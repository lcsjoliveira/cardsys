"""Module to keep server routes"""
from starlette.routing import Route
from actions.card_action import CardAction
import settings

BASE_PATH = '/cards/v1'

class Router:
    """Class to represent server routes"""

    def get_routes():
        """Provides server routes
        
        Returns:
            list -- A list of Route objects
        """        

        return [
            Route(f'{BASE_PATH}/cards',
                CardAction().search_customer_cards, methods=["GET"])
        ]
