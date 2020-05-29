"""Env vars"""

from starlette.config import Config

CONFIG = Config(".env")

AUTH_HOST = CONFIG('AUTH_HOST', default='http://localhost:3100')
AUTH_URL = CONFIG('AUTH_HOST', default='http://localhost:3100')
JWE_SECRET_KEY = CONFIG('JWE_SECRET_KEY', default='JWE_SECRET_KEY')
DM_CARD_HOST = CONFIG('DM_CARD_HOST', default='http://dmcardhost')
AWS_SSM_URL = CONFIG('AWS_SSM_URL', default=None)

# CardSys Stuff
SERVICE_PORT = CONFIG('SERVICE_PORT', default=4000)
SERVICE_HOST = CONFIG('SERVICE_HOST', default='0.0.0.0')

ENVIRONMENT = CONFIG('ENVIRONMENT', default='development')
