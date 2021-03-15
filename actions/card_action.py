"""Module to handler requests to card actions"""
import logging
import traceback
from datetime import datetime

from authlib.authlib import require_authentication
from dateutil.relativedelta import relativedelta
from utilslib import response_generator
from utilslib.exceptions.server import (
    RequestError,
    ServerException
)
from services.card_service import (
    CardService,
    RetrieveCardFailedException,
    InvalidCardNumberException
)
from parser.dmcard.dmcard import DMCardParser
from services.invoice_legacy import InvoiceLegacyService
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
from services.cvc_card import CVCCardService
from services.invoice_expiration_card import InvoiceExpirationService
LOGGER = logging.getLogger('sLogger')


class CardAction:
    """CardAction has methods to handle HTTP requests to cards actions"""

    @require_authentication
    async def search_customer_cards(self, _, account_data):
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

        except (RetrieveCardFailedException, RequestError):
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical("Error on getting cards")

            return response_generator.generate(
                data=[],
                message=[PROBLEM_RETRIEVING_CARDS],
                status_code=500,
                token=account_data["token"]
            )

        except (ServerException, Exception):
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical("Error on getting cards")

            return response_generator.generate(
                data=[],
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data["token"]
            )

    @require_authentication
    async def get_card_invoices(self, request, account_data):
        try:
            LOGGER.debug(f'Retrieving invoices to account {account_data["account"]["id"]}')
            invoices_interface = InvoiceLegacyService()
            card_id = request.path_params.get('card_id')
            invoices = invoices_interface.get_invoices_legacy(
                card_id=card_id
            )
            return response_generator.generate(
                data=invoices,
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
            LOGGER.critical('The server to get invoices is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on generate invoices')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )
        # try:
        #     LOGGER.debug(f'Retrieving card transactions to account {account_data["account"]["id"]}')
        #     tax_id = account_data["account"]["tax_id"]
        #
        #     card_interface = CardService()
        #     card_id = request.path_params['card_id']
        #
        #     year_and_month = datetime.now()
        #     year_and_month = year_and_month.strftime("%Y%m")
        #
        #     if "month" in request.query_params:
        #         year_and_month = request.query_params["month"]
        #         try:
        #             year_and_month = datetime.strptime(year_and_month, '%m/%Y')
        #             year_and_month = year_and_month.strftime("%Y%m")
        #         except Exception as err:
        #             LOGGER.debug(traceback.format_exc())
        #             LOGGER.error(err)
        #             return response_generator.generate({}, [INVALID_DATE_FORMAT],
        #                                                422,
        #                                                token=account_data["token"])
        #
        #     customer_card_transactions = card_interface.get_card_transactions(
        #         tax_id=tax_id,
        #         card_id=card_id,
        #         year_and_month=year_and_month
        #     )
        #
        #     LOGGER.debug('Card transactions obtained successfully')
        #
        #     return response_generator.generate(
        #         data=customer_card_transactions,
        #         token=account_data["token"]
        #     )
        #
        # except RetrieveCardFailedException:
        #     LOGGER.debug(traceback.format_exc())
        #     LOGGER.critical("Error on getting cards")
        #
        #     return response_generator.generate(
        #         data=[],
        #         message=[PROBLEM_RETRIEVING_CARD_TRANSACTIONS],
        #         status_code=500,
        #         token=account_data["token"]
        #     )
        #
        # except InvalidCardNumberException:
        #     LOGGER.debug('Invalid card number informed')
        #
        #     return response_generator.generate(
        #         data=[],
        #         message=[INVALID_CARD_NUMBER],
        #         status_code=400,
        #         token=account_data["token"]
        #     )
        #
        # except Exception as ex:
        #     LOGGER.debug(traceback.format_exc())
        #     LOGGER.critical(ex)
        #
        #     return response_generator.generate(
        #         data=[],
        #         message=[CRITICAL_ERROR],
        #         status_code=500,
        #         token=account_data["token"]
        #     )

    @require_authentication
    async def get_cvc(self, request, account_data):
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
            LOGGER.critical('The server to get CVC is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on generate CVC')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def get_invoice_expirations(self, request, account_data):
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
                data=[],
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.critical('The server to get invoice expiration day is currently unavailable')
            return response_generator.generate(
                data=[],
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on generate invoice expiration day')

            return response_generator.generate(
                data=[],
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def change_card_invoice_expire_day(self, request, account_data):
        try:
            body = await request.json()
            LOGGER.debug(f'Updating card invoice expire day to account {account_data["account"]["id"]}')

            card_service = CardService()
            card_id = request.path_params.get('card_id')
            expiration_day = body.get('invoice_expiration')

            new_expiration_date = card_service.update_card_invoice_expiration_date(card_id, expiration_day)

            return response_generator.generate(
                data=new_expiration_date,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.warning('DMCard server respond with a error')
            parser = DMCardParser()
            message, data = parser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

        except RetrieveCardFailedException:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Failed to retrieve card from dmcard')
            return response_generator.generate(
                data=[],
                message=[SERVICE_UNAVAILABLE],
                status_code=500,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(f'Unknown exception when trying to change expire invoice')

            return response_generator.generate(
                data=[],
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )
