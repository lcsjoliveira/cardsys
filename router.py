"""Module to keep server routes"""
from starlette.routing import Route

from actions.block_unblock_card_action import BlockUnblockCardAction
from actions.card_action import CardAction

BASE_PATH = '/cards/v1'
GET_METHOD = 'GET'
PATCH_METHOD = 'PATCH'
POST_METHOD = 'POST'


class Router:
    """Class to represent server routes"""

    def get_routes(self):
        """Provides server routes

        Returns:
            list -- A list of Route objects
        """

        return [
            Route(
                f'{BASE_PATH}/cards',
                CardAction().search_customer_cards,
                methods=[GET_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/invoices',
                CardAction().get_card_invoices,
                methods=[GET_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/block',
                BlockUnblockCardAction().block_card,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/unblock',
                BlockUnblockCardAction().unblock_card,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/cvc',
                CardAction().get_cvc,
                methods=[GET_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/invoice_expiration',
                CardAction().get_invoice_expirations,
                methods=[GET_METHOD]
            ),
            Route(
                f"{BASE_PATH}/card/{{card_id}}/change_password",
                CardAction().change_card_password,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/invoice_expiration',
                CardAction().change_card_invoice_expire_day,
                methods=[PATCH_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/temporary_password',
                CardAction().temporary_password,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/contact',
                CardAction().get_card_contact,
                methods=[GET_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/increase_limit',
                CardAction().increase_limit,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/validate_password',
                CardAction().validate_password,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/validate_password/verify',
                CardAction().verify_password,
                methods=[GET_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/unblock_permanent',
                CardAction().unblock_permanent,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/unblock_token',
                CardAction().unblock_token,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/details',
                CardAction().get_details,
                methods=[GET_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/ecoinvoice',
                CardAction().subscribe_ecoinvoice,
                methods=[POST_METHOD]
            ),
            Route(
                f'{BASE_PATH}/card/{{card_id}}/email',
                CardAction().update_email,
                methods=[PATCH_METHOD]
            )
        ]
