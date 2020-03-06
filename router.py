from starlette.routing import Route
from actions.card_action import CardAction
import settings

BASE_PATH = '/card/v1'

class Router:

    def get_routes():
        return [
            Route(f'{BASE_PATH}/cards',
                CardAction().search_customer_cards, methods=["GET"])
        ]
