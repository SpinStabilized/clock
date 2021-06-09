# -*- coding: utf-8 -*-
"""Module contains the main application definition.

"""
from __future__ import annotations

import logging
import wx

from typing import Tuple, Union

from .MainFrame import MainFrame
from .AppConfig import AppConfig

logger: logging.Logger = logging.getLogger(__name__)

class ClockApp(wx.App):
    """The main application object, subclass of `wx.App`.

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
        super(ClockApp, self).__init__(*args, **kwargs)

        self.app_config: Union[AppConfig, None] = None
        self.main_frame: Union[MainFrame, None] = None

    @property
    def DEFAULT_APP_SIZE(self) -> Tuple[int, int]:
        """Default main window size."""
        return (700, 200)

    @property
    def HUMAN_APP_NAME(self) -> str:
        """The title of the application"""
        return 'Clock'

    @property
    def MACHINE_APP_NAME(self) -> str:
        """The machine-useable title of the application."""
        return 'Clock'

    def OnInit(self) -> None:
        """Application object initialization.

        """
        self.app_config = AppConfig()

        self.main_frame = MainFrame(self.app_config, None,
                                    size=self.DEFAULT_APP_SIZE,
                                    title=self.HUMAN_APP_NAME)
        self.main_frame.Show()
        return True
