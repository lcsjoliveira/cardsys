""" Logging configuration, to store all steps in software. """
import logging
import uvicorn
from logging.config import fileConfig
from starlette.applications import Starlette

import settings
from router import Router

fileConfig('config/logging_config.ini')
LOGGER = logging.getLogger('sLogger')


def main():
    """
    Main application
    """
    LOGGER.info(f'###### CardSys - Initialized  #####')

    app = Starlette(debug=True, routes=Router().get_routes())
    uvicorn.run(app, host=settings.SERVICE_HOST, port=settings.SERVICE_PORT)


if __name__ == '__main__':
    settings.init()
    main()
