#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Mutli-Timezone Clock Application

Notes
-----
See ``README.rst`` for more information on the development and build environments.

"""
from __future__ import annotations

import logging
import sys

from PyQt5.QtWidgets import QApplication

from clockui import MainWindow

# Configure the logging functionality
logging.basicConfig(filename='clock.log',
                    filemode='w',
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    level=logging.DEBUG)
logger: logging.Logger = logging.getLogger(__name__)

def main() -> None:
    """Execute the setup of the `MainWindow` and enter the ``Qt`` GUI loop.

    """
    logger.debug('Clock Application Startup')
    app = QApplication([])
    window = MainWindow()
    sys.exit(app.exec_())


if __name__ == '__main__':
    import signal
    import platform

    # More work needs to be done for building on a MS Windows platform. However,
    # when building for Windows, this flag needs to be set to ensure that the
    # fonts are sharp and not blurry.
    #
    # The flag is set in a ``try`` and ``except`` block pair but we can simply
    # pass along if we encounter an exception. We catch and pass to prevent the
    # exception from stopping the application load.
    if platform.system() == 'Windows':
        import ctypes
        try:
            logger.info(
                'Running on MS Windows, setting DPI awareness for font clarity.')
            ctypes.windll.shcore.SetProcessDpiAwareness(True)
        except:
            pass

    signal.signal(signal.SIGINT, signal.default_int_handler)
    try:
       main()
    except KeyboardInterrupt:
        logger.warning('Application exited via Ctrl-C.')
        sys.exit(0)
