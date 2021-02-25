"""Module to handler requests to card actions"""
import logging
import traceback
from datetime import datetime

from authlib.authlib import require_authentication
from dateutil.relativedelta import relativedelta
from utilslib import response_generator
from utilslib.exceptions.server import RequestError, ServerException

from services.api.card_service import CardService, RetrieveCardFailedException, InvalidCardNumberException
from services.cvc_card import CVCCardService
from services.invoice_expiration_card import InvoiceExpirationService
from utils.system_messages import (
    CRITICAL_ERROR,
    PROBLEM_RETRIEVING_CARDS,
    PROBLEM_RETRIEVING_CARD_TRANSACTIONS,
    INVALID_DATE_FORMAT,
    INVALID_CARD_NUMBER,
    CARD_NOT_FOUND,
    CVC_CARD,
    SERVICE_UNAVAILABLE
)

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
            if not isinstance(customer_cards_retrieved, list):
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

    @require_authentication
    async def month_year_to_card_invoice(self, request, account_data):
        """
        '/cards/v1/card_invoice_month_year':
        get:
          security:
            - Bearer: []
          tags:
            - search customer cards
          operationId: get_card_transactions_month_year
          responses:
            '200':
              description: Month and year to show in invoice
              schema:
                properties:
                  data:
                    example: ["06/2020","05/2020","04/2020"]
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
                   example: []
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
                        - code: C000
                          message: Unknown error
        """
        LOGGER.debug('Returning last 12 months')
        try:
            now = datetime.now()
            next_month = now + relativedelta(months=1)
            months_and_years = [next_month.strftime('%m/%Y')]
            for times in range(1, 12):
                months_and_years.append(
                    (next_month - relativedelta(months=times)).strftime('%m/%Y')
                )
            months_and_years.reverse()
            return response_generator.generate(
                data=months_and_years,
                status_code=200,
                token=account_data["token"]
            )

        except Exception as exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(exception)

            return response_generator.generate(
                data=[],
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data["token"]
            )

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

            card_interface = CardService()
            card_id = request.path_params['card_id']

            year_and_month = datetime.now()
            year_and_month = year_and_month.strftime("%Y%m")

            if "month" in request.query_params:
                year_and_month = request.query_params["month"]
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

        except InvalidCardNumberException:
            LOGGER.debug('Invalid card number informed')

            return response_generator.generate(
                data=[],
                message=[INVALID_CARD_NUMBER],
                status_code=400,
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

    @require_authentication
    async def get_cvc(self, request, account_data):
        """
        '/cards/v1/card/{card_id}/cvc':
          parameters:
            - in: path
              name: card_id
              type: string
              required: true
              description: Card ID
        """
        try:
            LOGGER.debug('CVC card')
            card_id = request.path_params.get('card_id')
            cvc = CVCCardService.cvc_card(card_id=card_id)
            return response_generator.generate(
                data=cvc,
                message=[CVC_CARD],
                status_code=200,
                token=account_data.get('token')
            )

        except RequestError:
            LOGGER.debug('Invalid or non-existent card id')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.debug('The server to get CVC is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception as exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on generate CVC')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def get_invoice_expirations(self, request, account_data):
        """
        '/cards/v1/cards/{card_id}/invoice_expiration':
          parameters:
            - in: path
              name: card_id
              type: string
              required: true
              description: Card ID
        """
        try:
            LOGGER.debug('Invoice expiration day')
            card_id = request.path_params.get('card_id')
            invoice_expiration = InvoiceExpirationService.invoice_expiration_day(card_id=card_id)
            return response_generator.generate(
                data=invoice_expiration,
                message=[],
                status_code=200,
                token=account_data.get('token')
            )

        except RequestError:
            LOGGER.debug('Invalid or non-existent card id')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.debug('The server to get invoice expiration day is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception as exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on generate invoice expiration day')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )
