# -*- coding: utf-8 -*-
"""Module contains the main application definition.

"""
from __future__ import annotations

import arrow
import logging
import sys

from PyQt5.Qt import PYQT_VERSION_STR
from PyQt5.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QMenu, QMenuBar, QMessageBox, QAction
from PyQt5.QtCore import QTimer
from typing import Tuple, Union, List

from .TimeDisplay import TimeDisplay
from .AppConfig import AppConfig

logger: logging.Logger = logging.getLogger(__name__)

class MainWindow(QMainWindow):
    """The main application window, subclass of `QMainWindow`.

    Notes
    -----
    No explicit parameters are necessary for this subclass. All positional
    arguments and keyword arguments for the parent class are passed to the
    parent's ``__init__()`` class.

    Parameters
    ----------
    *args
        Variable length argument list.
    **kwargs
        Arbitrary keyword arguments.

    """

    def __init__(self, *args, **kwargs) -> None:
        super(MainWindow, self).__init__(*args, **kwargs)
        self.app_config: AppConfig = AppConfig()
        self.initUI()
        self.timer: QTimer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(500)
    
    def initUI(self) -> None:
        """Initialize UI Elements"""
        layout: QVBoxLayout = QVBoxLayout()

        self.time_displays: List = []
        for tz_info in self.app_config.timezones:
            self.time_displays.append(TimeDisplay(tz_info))
            layout.addWidget(self.time_displays[-1])

        layout.setContentsMargins(0, 0, 0, 0)
        main_widget: QWidget = QWidget()
        main_widget.setLayout(layout)
        self.setCentralWidget(main_widget)    

        self.setWindowTitle(self.HUMAN_APP_NAME)
        self.create_menu_bar()
        self.show()
    
    def update_time(self) -> None:
        """Timer at the heart of the clock."""
        self.timer.stop()
        now: Arrow = arrow.utcnow()
        for display in self.time_displays:
            display.update(now)
        residual_wait: int = min([1000, max([1, 1000 - (arrow.utcnow().microsecond/1000)])])
        self.timer.start(residual_wait)

    def create_menu_bar(self) -> None:
        """Create the menu bar, populate, and connect actions. """
        self.aboutAction: QAction = QAction('About', self)
        menuBar: QMenuBar = self.menuBar()
        app_menu: QMenu = menuBar.addMenu('File')
        app_menu.addAction(self.aboutAction)
        self.aboutAction.triggered.connect(self.about_action)
    
    def about_action(self) -> None:
        """Method called when the application About menu item is selected.
        """
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setWindowTitle(f'About {self.HUMAN_APP_NAME}')
        about_message = [
            f'Clock Version {self.APPLICATION_VERSION}',
            f'Python Version {sys.version.split(" ")[0]}',
            f'PyQt Version: {PYQT_VERSION_STR}']
        msg.setInformativeText('\n'.join(about_message))
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec_()


    @property
    def HUMAN_APP_NAME(self) -> str:
        """The title of the application"""
        return 'Clock'

    @property
    def MACHINE_APP_NAME(self) -> str:
        """The machine-useable title of the application."""
        return 'Clock'
    
    @property
    def APPLICATION_VERSION(self) -> str:
        """The application version"""
        return '0.2.0'
