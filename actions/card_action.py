"""Module to handler requests to card actions"""
import logging
import traceback
from datetime import datetime

from authlib.authlib import require_authentication
from starlette.responses import JSONResponse
from utilslib import response_generator
from utilslib.exceptions.database import RedisConnectionError
from utilslib.exceptions.server import (
    RequestError,
    ServerException
)
from utilslib.exceptions.validations import (
    InvalidFieldValueError,
    RequiredFieldsError
)

from exceptions.card import RetrieveCardFailedException, DoesNotBelongException, TokenSmsExpiredException
from exceptions.dmcard import (
    RecentlyChangedDueDate,
    IncreasePeriodNotAllowed,
    PasswordValidationIsRequired,
    NotPossibleChangeDueDate
)
from exceptions.invoice import CardDoesNotBelongToClient
from parsers.dmcard.dmcard import DMCardParser
from services.card_service import (
    CardService,
    RetrieveCardFailedException,
    ChangePeriodNotAllowed
)
from services.cvc_card import CVCCardService
from services.dmcard_contact import DMCardContactService
from services.invoice_expiration_card import InvoiceExpirationService
from services.invoices import InvoicesService
from utils.system_messages import (
    CRITICAL_ERROR,
    PROBLEM_RETRIEVING_CARDS,
    CARD_NOT_FOUND,
    CVC_CARD,
    SERVICE_UNAVAILABLE,
    PASSWORD_CARD_UPDATED,
    INVALID_VALUE,
    MISSING_REQUIRED_FIELDS,
    CARD_CONTACT_NOT_FOUND,
    INCREASE_LIMIT,
    ONLY_ADMIN_ALLOWED,
    PASSWORD_VALIDATION_IS_REQUIRED,
    TOKEN_SMS_EXPIRED,
    TOKEN_SMS_SENT,
    INVOICE_ACQUIRED,
    INVALID_PAYLOAD
)

LOGGER = logging.getLogger('sLogger')


class CardAction:
    """CardAction has methods to handle HTTP requests to cards actions"""

    @require_authentication
    async def search_customer_cards(self, _, account_data):
        try:
            LOGGER.debug(f'Retrieving cards data to account {account_data["account"]["id"]}')
            tax_id = account_data["account"]["tax_id"]

            card_interface = CardService()
            customer_cards_retrieved = card_interface.get_customer_cards_by_tax_id(
                tax_id=tax_id,
                mask_sensitive_data=True
            )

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
            invoices_interface = InvoicesService()
            tax_id = account_data.get('account').get('tax_id')
            card_id = request.path_params.get('card_id')
            invoices = invoices_interface.get_invoices(
                card_id=card_id,
                tax_id=tax_id
            )
            return response_generator.generate(
                data=invoices,
                status_code=200,
                token=account_data.get('token')
            )

        except (RequestError, CardDoesNotBelongToClient):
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

    @require_authentication
    async def get_cvc(self, request, account_data):
        try:
            LOGGER.debug('CVC card')
            card_id = request.path_params.get('card_id')
            cvc = CVCCardService.cvc_card(card_id=card_id, tax_id=account_data["account"]["tax_id"])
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
            tax_id = account_data.get('account').get('tax_id')
            card_id = request.path_params.get('card_id')
            invoice_expiration = InvoiceExpirationService.invoice_expiration_day(card_id=card_id, tax_id=tax_id)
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

            tax_id = account_data.get('account').get('tax_id')
            card_id = request.path_params.get('card_id')
            expiration_day = body.get('invoice_expiration')

            new_expiration_date = CardService().update_card_invoice_expiration_date(card_id, expiration_day, tax_id)

            return response_generator.generate(
                data=new_expiration_date,
                token=account_data.get('token')
            )

        except DoesNotBelongException:
            LOGGER.debug('Card id does not belong to the user')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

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

        except ChangePeriodNotAllowed as exception:
            LOGGER.debug('Period to change, not possible to update')
            return response_generator.generate(
                message=[exception.message],
                status_code=422,
                token=account_data.get('token')
            )

        except RecentlyChangedDueDate as exception:
            LOGGER.debug('Recently changed due date')
            return response_generator.generate(
                data=exception.data,
                message=[exception.messages],
                status_code=422,
                token=account_data.get('token')
            )

        except NotPossibleChangeDueDate as exception:
            LOGGER.debug('It is not possible to change the due date as there is an overdue invoice')
            return response_generator.generate(
                data=exception.data,
                message=[exception.messages],
                status_code=422,
                token=account_data.get('token')
            )

        except Exception as ex:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical(f'Unknown exception when trying to change expire invoice: {ex}')

            return response_generator.generate(
                data={},
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def change_card_password(self, request, account_data):
        try:
            LOGGER.debug('Changing card password')
            body = await request.json()
            tax_id = account_data.get("account", {}).get("tax_id")
            card_id = request.path_params.get('card_id')

            data = CardService().update_card_password(
                payload=body,
                card_id=card_id,
                tax_id=tax_id
            )

            LOGGER.debug('Card password updated successfully')
            return response_generator.generate(
                data=data,
                message=[PASSWORD_CARD_UPDATED],
                token=account_data.get('token')
            )

        except DoesNotBelongException:
            LOGGER.debug('Card id does not belong to the user')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.critical('The server update card password is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on update card password')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def temporary_password(self, request, account_data):
        try:
            LOGGER.debug('Card temporary password')
            body = await request.json()
            tax_id = account_data.get('account', {}).get('tax_id')
            card_id = request.path_params.get('card_id')

            message = CardService().temporary_password(
                payload=body,
                card_id=card_id,
                tax_id=tax_id
            )

            return response_generator.generate(
                message=[message],
                token=account_data.get('token')
            )

        except RequiredFieldsError as error:
            LOGGER.info("missing required field")
            messages = []
            for field in error.missing_fields:
                message = MISSING_REQUIRED_FIELDS
                message["field"] = field
                messages.append(message)

            return response_generator.generate(
                message=messages,
                status_code=422,
                token=account_data.get('token')
            )

        except InvalidFieldValueError as error:
            LOGGER.info(f"Invalid value to fields {error.invalid_fields}")
            messages = []
            for field in error.invalid_fields:
                message = INVALID_VALUE
                message["field"] = field
                messages.append({**message})

            return response_generator.generate(
                message=messages,
                status_code=422,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('The server card temporary password is currently unavailable')

            error_response = response_generator.generate(
                data={},
                message=[system_messages.SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data["token"]
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on card temporary password')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def get_card_contact(self, request, account_data):
        try:
            LOGGER.debug(f'Retrieving contacts to account {account_data["account"]["id"]}')
            tax_id = account_data.get('account', {}).get('tax_id')
            card_id = request.path_params.get('card_id')
            contact_interface = DMCardContactService()

            contact = contact_interface.get_card_contact(
                card_id=card_id,
                tax_id=tax_id
            )
            return response_generator.generate(
                data=contact,
                status_code=200,
                token=account_data.get('token')
            )

        except DoesNotBelongException:
            LOGGER.debug('Card id does not belong to the user')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except RequestError:
            LOGGER.debug('Invalid or non-existent card contact')
            return response_generator.generate(
                message=[CARD_CONTACT_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.critical('The server to get card contact is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on generate card contact')
            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def increase_limit(self, request, account_data):
        try:
            LOGGER.debug('Card increase limit')
            tax_id = account_data.get('account', {}).get('tax_id')
            card_id = request.path_params.get('card_id')

            data = CardService().increase_limit(
                card_id=card_id,
                tax_id=tax_id,
                check_time=datetime.now().time()
            )

            LOGGER.debug('Card increase limit successfully')
            return response_generator.generate(
                data=data,
                message=[INCREASE_LIMIT],
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

        except IncreasePeriodNotAllowed as exception:
            LOGGER.debug('Period not allowed, not increase limit')
            return response_generator.generate(
                data=exception.data,
                message=[exception.message],
                status_code=422,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.critical('The server card increase limit is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on card increase limit')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def validate_password(self, request, account_data):
        try:
            LOGGER.debug('Card validate password')
            body = await request.json()
            tax_id = account_data.get('account', {}).get('tax_id')
            account_id = account_data.get('account', {}).get('id')
            card_id = request.path_params.get('card_id')

            message = CardService().validate_password(
                payload=body,
                card_id=card_id,
                tax_id=tax_id,
                account_id=account_id
            )

            return response_generator.generate(
                data={},
                message=[message],
                token=account_data.get('token')
            )

        except RequiredFieldsError as error:
            LOGGER.info("missing required field")
            messages = []
            for field in error.missing_fields:
                message = MISSING_REQUIRED_FIELDS
                message["field"] = field
                messages.append(message)

            return response_generator.generate(
                message=messages,
                status_code=400,
                token=account_data.get('token')
            )

        except InvalidFieldValueError as error:
            LOGGER.info(f"Invalid value to fields {error.invalid_fields}")
            messages = []
            for field in error.invalid_fields:
                message = INVALID_VALUE
                message["field"] = field
                messages.append({**message})

            return response_generator.generate(
                message=messages,
                status_code=422,
                token=account_data.get('token')
            )

        except DoesNotBelongException:
            LOGGER.debug('Card id does not belong to the user')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

    @require_authentication
    async def verify_password(self, request, account_data):
        try:
            LOGGER.debug('Start verify password')
            if not account_data.get('account').get('is_admin'):
                LOGGER.warning(f'Unauthorized for {account_data}')
                return response_generator.generate(
                    message=[ONLY_ADMIN_ALLOWED],
                    status_code=403
                )
            account_id = request.query_params.get('account_id')
            card_id = request.path_params.get('card_id')

            CardService().verify_password(
                account_id=account_id,
                card_id=card_id
            )

            LOGGER.debug('Password has been validated')
            return JSONResponse(status_code=200)

        except PasswordValidationIsRequired:
            LOGGER.debug('Password has not been validated')
            return response_generator.generate(
                message=[PASSWORD_VALIDATION_IS_REQUIRED],
                status_code=422,
                token=account_data.get('token')
            )

        except RedisConnectionError:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Redis server error')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on card verify password')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def unblock_permanent(self, request, account_data):
        try:
            LOGGER.debug('Permanent unblock of the card')
            body = await request.json()
            tax_id = account_data.get('account', {}).get('tax_id')
            card_id = request.path_params.get('card_id')

            data = CardService().unblock_permanent(
                payload=body,
                card_id=card_id,
                tax_id=tax_id
            )

            LOGGER.debug('Permanent unblock successfully')
            return response_generator.generate(
                data=data,
                message=[],
                token=account_data.get('token')
            )

        except RequiredFieldsError as error:
            LOGGER.info('missing required field')
            messages = []
            for field in error.missing_fields:
                message = MISSING_REQUIRED_FIELDS
                message['field'] = field
                messages.append({**message})

            return response_generator.generate(
                message=messages,
                status_code=400,
                token=account_data.get('token')
            )

        except InvalidFieldValueError as error:
            LOGGER.info(f'Invalid value to fields {error.invalid_fields}')
            messages = []
            for field in error.invalid_fields:
                message = INVALID_VALUE
                message['field'] = field
                messages.append({**message})

            return response_generator.generate(
                message=messages,
                status_code=422,
                token=account_data.get('token')
            )

        except DoesNotBelongException:
            LOGGER.debug('Card id does not belong to the user')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except TokenSmsExpiredException:
            LOGGER.debug('Token sms has been expired')
            return response_generator.generate(
                message=[TOKEN_SMS_EXPIRED],
                status_code=422,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.critical('The server permanent unblock card is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except RedisConnectionError:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Redis server error')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on permanent unblock card')
            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def get_details(self, request, account_data):
        try:
            LOGGER.debug(f'Retrieving details to account {account_data["account"]["id"]}')
            tax_id = account_data.get('account', {}).get('tax_id')
            card_id = request.path_params.get('card_id')
            details_interface = CardService()

            details = details_interface.get_details(
                card_id=card_id,
                tax_id=tax_id
            )
            return response_generator.generate(
                data=details,
                status_code=200,
                token=account_data.get('token')
            )

        except DoesNotBelongException:
            LOGGER.debug('Card id does not belong to the user')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except RequestError:
            LOGGER.debug('Invalid or non-existent card details')
            return response_generator.generate(
                message=[CARD_CONTACT_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.critical('The server to get card details is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on generate card details')
            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def subscribe_ecoinvoice(self, request, account_data):
        try:
            LOGGER.info('Start subscribe ecoinvoice')

            tax_id = account_data["account"]["tax_id"]
            card_id = request.path_params.get('card_id')

            CardService().subscribe_card_to_ecoinvoice(
                tax_id=tax_id,
                card_id=card_id
            )

            LOGGER.info('Card has been subscribed to ecoinvoice')
            return response_generator.generate(
                message=[INVOICE_ACQUIRED],
                status_code=200,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.critical('The server card get contact or subscribe ecoinvoice is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on card subscribe ecoinvoice')
            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def unblock_token(self, request, account_data):
        try:
            LOGGER.debug('Unblock token card')
            body = await request.json()
            tax_id = account_data.get('account', {}).get('tax_id')
            card_id = request.path_params.get('card_id')

            data = CardService().unblock_token(
                payload=body,
                card_id=card_id,
                tax_id=tax_id
            )

            LOGGER.debug('Unblock token card successfully')
            return response_generator.generate(
                data=data,
                message=[TOKEN_SMS_SENT],
                token=account_data.get('token')
            )

        except RequiredFieldsError as error:
            LOGGER.info('missing required field')
            messages = []
            for field in error.missing_fields:
                message = MISSING_REQUIRED_FIELDS
                message['field'] = field
                messages.append({**message})

            return response_generator.generate(
                message=messages,
                status_code=400,
                token=account_data.get('token')
            )

        except InvalidFieldValueError as error:
            LOGGER.info(f'Invalid value to fields {error.invalid_fields}')
            messages = []
            for field in error.invalid_fields:
                message = INVALID_VALUE
                message['field'] = field
                messages.append({**message})

            return response_generator.generate(
                message=messages,
                status_code=422,
                token=account_data.get('token')
            )

        except DoesNotBelongException:
            LOGGER.debug('Card id does not belong to the user')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

        except ServerException:
            LOGGER.critical('The server unblock token card is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except RedisConnectionError:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Redis server error')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )

        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on unblock token card')

            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )

    @require_authentication
    async def update_email(self, request, account_data):
        try:
            LOGGER.info('Start ecoinvoice email update')

            tax_id = account_data["account"]["tax_id"]
            card_id = request.path_params.get('card_id')

            body = await request.json()

            CardService().update_email(
                tax_id=tax_id,
                card_id=card_id,
                email=body.get("email")
            )

            LOGGER.info('Card email has been updated')
            return response_generator.generate(
                status_code=200,
                token=account_data.get('token')
            )

        except RequestError as error:
            LOGGER.debug('DMCard server respond with a error')
            message, data = DMCardParser.error_message(error.body)

            return response_generator.generate(
                data=data,
                message=[message],
                status_code=422,
                token=account_data.get('token')
            )

        except InvalidFieldValueError:
            LOGGER.info("Invalid value to field email")
            return response_generator.generate(
                message=[INVALID_PAYLOAD],
                status_code=422,
                token=account_data.get('token')
            )
        except DoesNotBelongException:
            LOGGER.debug('Card id does not belong to the user')
            return response_generator.generate(
                message=[CARD_NOT_FOUND],
                status_code=404
            )
        except ServerException:
            LOGGER.critical('The server card update email is currently unavailable')
            return response_generator.generate(
                message=[SERVICE_UNAVAILABLE],
                status_code=503,
                token=account_data.get('token')
            )
        except Exception:
            LOGGER.debug(traceback.format_exc())
            LOGGER.critical('Unknow error on card update email')
            return response_generator.generate(
                message=[CRITICAL_ERROR],
                status_code=500,
                token=account_data.get('token')
            )
