from starlette.applications import Starlette
import uvicorn
import logging
import settings
import os
from router import Router
from logging.config import fileConfig

""" Logging configuration, to store all steps in software. """

fileConfig('config/logging_config.ini')
logger = logging.getLogger('sLogger')


def main():
    logger.info(f'###### CardSys - Initialized  #####')
    logger.info(f'###### CardSys #####')

    APP = Starlette(debug=True, routes=Router.get_routes())
    uvicorn.run(APP, host=settings.SERVICE_HOST, port=settings.SERVICE_PORT)


if __name__ == '__main__':
    main()