""" Env vars and process management"""
import logging
import os
import threading
import time

import traceback
from starlette.config import Config
from utilslib.environment_variables import keep_update_variables

from actions.call_lambda_function import invoke_lambda

# Fixed vars
LOGGER = logging.getLogger('sLogger')
ENVIRONMENT = os.environ.get('ENVIRONMENT', 'development')
VAR_PATH = f'/deploy_configs/{ENVIRONMENT}'
SERVICE_PORT = os.environ.get('SERVICE_PORT', default=4000)
SERVICE_HOST = os.environ.get('SERVICE_HOST', default='0.0.0.0')
AWS_SSM_URL = os.environ.get('AWS_SSM_URL', default=None)
TIME_INTERVAL_UPDATE_WHITELIST = 600

# Dynamic vars
VARIABLES_NAME = [
    f'{VAR_PATH}/AUTH_URL',
    f'{VAR_PATH}/DM_CARD_API_URL',
    f'{VAR_PATH}/JWE_SECRET_KEY',
    f'{VAR_PATH}/WHITELIST_DYNAMODB_TABLE',
    f'{VAR_PATH}/LAMBDA_ARN'
]
DM_CARD_API_URL = None


def init():
    """
    Initialize loads
    """
    LOGGER.info(f'Environment {ENVIRONMENT}')
    try:
        load_variables()
    except Exception as error:
        LOGGER.debug(traceback.format_exc())
        LOGGER.critical(error)
        raise EnvironmentVariableException(error)


def load_variables():
    """
    Identify the environment
    """
    if ENVIRONMENT == 'development':
        load_from_dot_env_file()
    elif ENVIRONMENT in ['production', 'staging']:
        load_from_ssm()


def load_from_dot_env_file():
    """
    Load vars from .env
    """
    LOGGER.info('Loading environment variables from .env file')
    config = Config('.env')
    global AUTH_URL
    global DM_CARD_API_URL
    global JWE_SECRET_KEY
    AUTH_URL = config('AUTH_URL', default='http://127.0.0.1:8000/auth/v1/auth_token')
    DM_CARD_API_URL = config('DM_CARD_API_URL', default='http://localhost')
    JWE_SECRET_KEY = config('JWE_SECRET_KEY', default='jwe-key')


def load_from_ssm():
    """
    Load from local ssm
    """
    LOGGER.info('Loading environment variables from SSM')
    global AUTH_URL
    global DM_CARD_API_URL
    global JWE_SECRET_KEY
    global WHITELIST_DYNAMODB_TABLE
    global LAMBDA_ARN
    AUTH_URL = None
    DM_CARD_API_URL = None
    JWE_SECRET_KEY = None
    WHITELIST_DYNAMODB_TABLE = None
    LAMBDA_ARN = None

    process = threading.Thread(
        target=keep_update_variables,
        args=(
            VARIABLES_NAME,
        ),
        daemon=True
    )

    whitelist_update = threading.Thread(
        target=start_updater_thread,
        daemon=True
    )

    process.start()
    whitelist_update.start()


class EnvironmentVariableException(Exception):
    """
    Custom exception environment
    """

    def __init__(self, *args):
        self.message = args[0]

    def __str__(self):
        return f'Environment variable exception {self.message}'


def start_updater_thread():
    """start thread to update scammer list within 10 minutes interval
    """
    global WHITE_LIST
    global WHITELIST_DYNAMODB_TABLE
    global LAMBDA_ARN

    try:
        while not WHITELIST_DYNAMODB_TABLE:
            time.sleep(1)

        lambda_payload = {
            "table_name": WHITELIST_DYNAMODB_TABLE
        }
        if ENVIRONMENT == 'staging':
            WHITE_LIST = [
                {'tax_id': '00135294800'}, {'tax_id': '00493721819'}, {'tax_id': '00755275888'},
                {'tax_id': '00774404639'}, {'tax_id': '09510554022'}, {'tax_id': '70692544070'}
            ]
        else:
            WHITE_LIST = invoke_lambda(LAMBDA_ARN, lambda_payload)

        threading.Timer(TIME_INTERVAL_UPDATE_WHITELIST, start_updater_thread).start()
    except Exception:
        LOGGER.debug(traceback.format_exc())
        LOGGER.critical("error updating white list")
