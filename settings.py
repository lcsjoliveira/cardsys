""" Env vars and process management"""
import logging
import os
import threading
import traceback

from starlette.config import Config
from utilslib.environment_variables import keep_update_variables

# Fixed vars
LOGGER = logging.getLogger('sLogger')
ENVIRONMENT = os.environ.get('ENVIRONMENT', 'development')
VAR_PATH = f'/deploy_configs/{ENVIRONMENT}'
SERVICE_PORT = os.environ.get('SERVICE_PORT', default=4000)
SERVICE_HOST = os.environ.get('SERVICE_HOST', default='0.0.0.0')
AWS_SSM_URL = os.environ.get('AWS_SSM_URL', default=None)
REDIS_DB_URL = os.environ.get('REDIS_DB_URL')

# Dynamic vars
AUTH_URL = None
DM_CARD_PROXY_API_URL = None
DM_CARD_PROXY_API_2_URL = None
DM_CARD_PROXY_API_3_URL = None
DM_CARD_PROXY_API_5_URL = None
JWE_SECRET_KEY = None
LAMBDA_ARN = None

VARIABLES_NAME = [
    f'{VAR_PATH}/AUTH_URL',
    f'{VAR_PATH}/DM_CARD_PROXY_API_URL',
    f'{VAR_PATH}/DM_CARD_PROXY_API_2_URL',
    f'{VAR_PATH}/DM_CARD_PROXY_API_3_URL',
    f'{VAR_PATH}/DM_CARD_PROXY_API_5_URL',
    f'{VAR_PATH}/JWE_SECRET_KEY',
    f'{VAR_PATH}/LAMBDA_ARN'
]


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
    global DM_CARD_PROXY_API_URL
    global DM_CARD_PROXY_API_2_URL
    global DM_CARD_PROXY_API_3_URL
    global DM_CARD_PROXY_API_5_URL
    global JWE_SECRET_KEY
    AUTH_URL = config('AUTH_URL', default='http://127.0.0.1:8000/auth/v1/auth_token')
    DM_CARD_PROXY_API_URL = config('DM_CARD_PROXY_API_URL', default='http://mock:9007')
    DM_CARD_PROXY_API_2_URL = config('DM_CARD_PROXY_API_2_URL', default='http://mock:9007')
    DM_CARD_PROXY_API_3_URL = config('DM_CARD_PROXY_API_3_URL', default='http://mock:9007')
    DM_CARD_PROXY_API_5_URL = config('DM_CARD_PROXY_API_5_URL', default='http://mock:9007')
    JWE_SECRET_KEY = config('JWE_SECRET_KEY', default='jwe-key')


def load_from_ssm():
    """
    Load from local ssm
    """
    LOGGER.info('Loading environment variables from SSM')
    global AUTH_URL
    global DM_CARD_PROXY_API_URL
    global DM_CARD_PROXY_API_2_URL
    global DM_CARD_PROXY_API_3_URL
    global DM_CARD_PROXY_API_5_URL
    global JWE_SECRET_KEY
    global LAMBDA_ARN
    AUTH_URL = None
    DM_CARD_PROXY_API_URL = None
    JWE_SECRET_KEY = None
    LAMBDA_ARN = None

    process = threading.Thread(
        target=keep_update_variables,
        args=(
            VARIABLES_NAME,
        ),
        daemon=True
    )

    process.start()


class EnvironmentVariableException(Exception):
    """
    Custom exception environment
    """

    def __init__(self, *args):
        self.message = args[0]

    def __str__(self):
        return f'Environment variable exception {self.message}'
