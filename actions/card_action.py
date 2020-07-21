"""Module to handler requests to card actions"""
import logging
import traceback
from datetime import datetime
from dateutil.relativedelta import relativedelta

from authlib.authlib import require_authentication
from utilslib import response_generator

from services.api.card_service import CardService, RetrieveCardFailedException
from utils.system_messages import CRITICAL_ERROR, \
    PROBLEM_RETRIEVING_CARDS, PROBLEM_RETRIEVING_CARD_TRANSACTIONS, INVALID_DATE_FORMAT

LOGGER = logging.getLogger('sLogger')


class CardAction:
    """CardAction has methods to handle HTTP requests to cards actions"""

    @require_authentication
    async def search_customer_cards(self, request, account_data):
        """
        '/cards/v1/cards':
        get:
          tags:
            - search customer cards
          operationId: search_customer_cards
          consumes: []
          produces:
            - application/json

          responses:
            '200':
              description: OK
              schema:
                properties:
                  data:
                    $ref: '#/definitions/cards'
                  message:
                    items:
                      type: object
                    type: array
                  notice:
                    items:
                      type: object
                    type: array
                  token:
                        type: string

            '500':
              description: Error on processing request
              schema:
                properties:
                  data:
                  type: object

                  message:
                    $ref: '#/definitions/message'

                  notice:
                    items:
                      type: object
                    type: array
                  token:
                      type: string
        definitions:
        message:
            type: array
            items:
            type: object
            properties:
                code:
                    type: string
                message:
                    type: string
            example:
                - code: E077
                message: Not possible retrieve customer's cards
                - code: C000
                message: Unknown error
        cards:
            type: array
            items:
            type: object
            properties:
                card:
                description: card number
                type: string
                better_shop_day:
                description: best day to buy
                type: number
                total_limit:
                description: card total limit
                type: number
                used_limit:
                description: card limit already used
                type: number
                company_id:
                description: company id that the belongs to
                type: number
                company_name:
                description: company name that the belongs to
                type: string
                status:
                description: status B means blocked and status L means that the card is not blocked
                type: string
        """
        try:
            LOGGER.debug(f'Retrieving cards data to account {account_data["account"]["id"]}')
            tax_id = account_data["account"]["tax_id"]

            card_interface = CardService()
            customer_cards_retrieved = card_interface.get_customer_cards_by_tax_id(tax_id=tax_id)

            LOGGER.debug('Cards obtained successfully, checking DMCard response')
            if type(customer_cards_retrieved) is not list:
                # TODO: Business definition if fail
                LOGGER.debug(f'Data returner to check: {customer_cards_retrieved}')
                customer_cards_retrieved = []

            return response_generator.generate(
                data=customer_cards_retrieved,
                token=account_data["token"]
            )

        except RetrieveCardFailedException as ex:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(ex)

            return response_generator.generate(
                data=[],
                message=[PROBLEM_RETRIEVING_CARDS],
                status_code=500,
                token=account_data["token"]
            )

        except Exception as ex:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(ex)

            return response_generator.generate(
                data=[],
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data["token"]
            )

    @staticmethod
    def _return_view(view: str):
        """

        """
        if view == 'month_year':
            now = datetime.now()
            months_and_years = [now.strftime('%m/%Y')]
            for times in range(1, 12):
                months_and_years.append(
                    (now - relativedelta(months=times)).strftime('%m/%Y')
                )
            return months_and_years

    @require_authentication
    async def get_card_transactions(self, request, account_data):
        """
        '/cards/v1/card/{card_id}/transactions':
        get:
          tags:
            - get card transactions
          operationId: get_card_transactions
          parameters:
            - in: path
              name: card_id
              type: string
              required: true
              description: Card ID
            - in: query
              name: date
              type: string
              description: Month and year - 02/2019 - MM/YYYY
            - in: query
              name: view
              type: string
              description: Type of view
          consumes: []
          produces:
            - application/json

          responses:
            '200':
              description: OK
              schema:
                properties:
                  data:
                    $ref: '#/definitions/card_transactions'
                  message:
                    items:
                      type: object
                    type: array
                  notice:
                    items:
                      type: object
                    type: array
                  token:
                        type: string
            '500':
              description: Error on processing request
              schema:
                properties:
                  data:
                  type: object

                  message:
                    $ref: '#/definitions/message'

                  notice:
                    items:
                      type: object
                    type: array

                  token:
                      type: string
            '422':
                description: Error on processing request
                schema:
                    properties:
                        data:
                            type: object
                    message:
                        $ref: '#/definitions/invalid_date_format'
                    notice:
                        items:
                            type: object
                            type: array
                    token:
                        type: string
        definitions:
            message:
                type: array
                items:
                    type: object
                    properties:
                        code:
                            type: string
                        message:
                            type: string
                example:
                    - code: E031
                    message: Invalid date format
            message:
                type: array
                items:
                type: object
                properties:
                    code:
                        type: string
                    message:
                        type: string
                example:
                    - code: E115
                    message: Não foi possivel obter a fatura, tente novamente mais tarde
                    - code: C000
                    message: Unknown error
            card_transactions:
                type: array
                items:
                type: object
                properties:
                    type:
                        description: transaction type
                        type: string
                    description:
                        description: transaction description
                        type: string
                    value:
                        description: transaction value
                        type: number
                    invoice_code:
                        description: invoice id
                        type: string
                    date:
                        description: transaction date
                        type: string
        """
        try:
            LOGGER.debug(f'Retrieving card transactions to account {account_data["account"]["id"]}')
            tax_id = account_data["account"]["tax_id"]
            view_name = request.query_params["view"]
            if view_name:
                view = self._return_view(view_name)
                data = {}
                if view:
                    data = {
                        'month_year': view
                    }

                return response_generator.generate(
                    data=data,
                    status_code=200,
                    token=account_data["token"]
                )

            card_interface = CardService()
            card_id = request.path_params['card_id']

            year_and_month = datetime.now()
            year_and_month = year_and_month.strftime("%Y%m")

            if "date" in request.query_params:
                year_and_month = request.query_params["date"]
                try:
                    year_and_month = datetime.strptime(year_and_month, '%m/%Y')
                    year_and_month = year_and_month.strftime("%Y%m")
                except Exception as err:
                    LOGGER.debug(traceback.format_exc())
                    LOGGER.error(err)
                    return response_generator.generate({}, [INVALID_DATE_FORMAT],
                                                       422,
                                                       token=account_data["token"])

            customer_card_transactions = card_interface.get_card_transactions(
                tax_id=tax_id,
                card_id=card_id,
                year_and_month=year_and_month
            )

            LOGGER.debug('Card transactions obtained successfully')

            return response_generator.generate(
                data=customer_card_transactions,
                token=account_data["token"]
            )

        except RetrieveCardFailedException as ex:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(ex)

            return response_generator.generate(
                data=[],
                message=[PROBLEM_RETRIEVING_CARD_TRANSACTIONS],
                status_code=500,
                token=account_data["token"]
            )

        except Exception as ex:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(ex)

            return response_generator.generate(
                data=[],
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data["token"]
            )
