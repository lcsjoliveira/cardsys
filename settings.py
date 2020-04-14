"""Env vars"""

from starlette.config import Config

CONFIG = Config(".env")

# Authsts host
AUTH_HOST = CONFIG('AUTH_HOST', default='http://localhost:3100')
AUTH_URL = CONFIG('AUTH_HOST', default='http://localhost:3100')
JWE_SECRET_KEY = CONFIG('JWE_SECRET_KEY', default='JWE_SECRET_KEY')

# BLACKOPS API
DM_CARD_HOST = CONFIG('DM_CARD_HOST', default='http://10.40.4.176')
DM_CARD_CONTEXT = CONFIG('DM_CARD_CONTEXT', default='DMCard/Test/ContaDigital/api')
DM_CARD_VERSION = CONFIG('DM_CARD_VERSION', default='v1')

# CardSys Stuff
SERVICE_PORT = CONFIG('SERVICE_PORT', default=4000)
SERVICE_HOST = CONFIG('SERVICE_HOST', default='0.0.0.0')

ENVIRONMENT = CONFIG('ENVIRONMENT', default='development')
