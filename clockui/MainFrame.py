# -*- coding: utf-8 -*-
"""Clock Main Display Frame Module

This module provides the primary application window frame for the Clock
application.

"""
from __future__ import annotations

import arrow
import logging
import sys
import wx

from .AppConfig import AppConfig
from .TimeDisplay import TimeDisplay

import clockui


logger: logging.Logger = logging.getLogger(__name__)


class MainFrame(wx.Frame):
    """ Clock Main Frame Class

    Parameters
    ----------
    app_config : sib2ui.AppConfig.AppConfig
        Application configuration management object.
    *args
        Variable length argument list.
    **kwargs
        Arbitrary keyword arguments.

    Notes
    -----
    All positional arguments and keyword arguments for the parent class are
    passed to the parent's ``__init__()`` class.

    """

    def __init__(self, app_config: clockui.AppConfig,
                 *args, **kwargs) -> None:
        super(MainFrame, self).__init__(*args, **kwargs)

        self.app_config: clockui.AppConfig.AppConfig = app_config

        self.pnl: wx.Panel = wx.Panel(self)

        self.time_displays = []
        for tz_info in self.app_config.timezones:
            self.time_displays.append(TimeDisplay(tz_info, self.pnl))
        
        self.pnl_sizer: wx.BoxSizer = wx.BoxSizer(wx.VERTICAL)
        for time_disp in self.time_displays:
            self.pnl_sizer.Add(time_disp, 0, wx.ALL | wx.EXPAND, 3)
        self.pnl.SetSizerAndFit(self.pnl_sizer)
        
        self.sizer: wx.BoxSizer = wx.BoxSizer(wx.VERTICAL)
        self.sizer.Add(self.pnl, 0, wx.ALL | wx.EXPAND, 3)
        self.SetSizerAndFit(self.sizer)

        self.makeMenuBar()

        self.on_timer()
        logger.info('Application Initialized')

    def on_timer(self):
        now = arrow.utcnow()
        for time_disp in self.time_displays:
            time_disp.update(now)
        residual_wait = min([1000, max([1, 1000 - (arrow.utcnow().microsecond/1000)])])
        print(residual_wait)
        wx.CallLater(residual_wait, self.on_timer)

    def makeMenuBar(self) -> None:
        """Build the menu bar for this application and add it to the application.

        """
        fileMenu: wx.Menu = wx.Menu()
        exitItem: wx.MenuItem = fileMenu.Append(wx.ID_EXIT)

        helpMenu: wx.Menu = wx.Menu()
        aboutItem: wx.MenuItem = helpMenu.Append(wx.ID_ABOUT)

        menuBar: wx.MenuBar = wx.MenuBar()
        menuBar.Append(fileMenu, "&File")
        menuBar.Append(helpMenu, "&Help")

        self.SetMenuBar(menuBar)

        self.Bind(wx.EVT_MENU, self.OnExit,  exitItem)
        self.Bind(wx.EVT_MENU, self.OnAbout, aboutItem)

    def OnExit(self, evt: wx.Event) -> None:
        """Method called when the application is exited.

        Parameters
        ----------
        evt
            Event that triggered the call to this method. Not currently used.
        
        """
        logger.info('Quitting...')
        wx.CallAfter(self.Close, True)

    def OnAbout(self, event: wx.Event) -> None:
        """Method called when the application About menu item is selected.

        Parameters
        ----------
        evt
            Event that triggered the call to this method. Not currently used.

        """
        about_message = ['Clock Version 0.0.0']
        about_message.append(
            'Python Version {}'.format(sys.version.split(' ')[0]))
        about_message.append('wx Version: {}'.format(wx.version()))
        wx.MessageBox('\n'.join(about_message),
                      "About Clock",
                      wx.OK | wx.ICON_INFORMATION)
