# -*- coding: utf-8 -*-
"""Defines the application GUI panel for display of time.

"""
from __future__ import annotations

import arrow
import json
import logging
import wx

from typing import Dict, List

class TimeDisplay(wx.Panel):
    """Defines the application GUI panel for display of the SIB2 data.

    Parameters
    ----------
    tz_info : list
        Information on the timezone for this display.
    parent : wx.Object
        The parent Frame/Panel/Window that contains this :class:`wx.Panel`.
    *args
        Variable length argument list.
    **kwargs
        Arbitrary keyword arguments.

    Notes
    -----
    All positional arguments and keyword arguments for the parent class are
    passed to the parent's ``__init__()`` class.

    """

    def __init__(self, tz_info:list, parent: wx.Object,
                 *args, **kwargs) -> None:
        super().__init__(parent, *args, **kwargs)
        self.parent: wx.Object = parent
        self.tz_label: str = tz_info[0]
        self.tz_id: str = tz_info[1]

        self.time_text: wx.StaticText = wx.StaticText(self)
        self.time_text.SetFont(
            wx.Font(30, wx.FONTFAMILY_TELETYPE, wx.NORMAL, wx.NORMAL, faceName="Courier New"))

        self.sizer: wx.BoxSizer = wx.BoxSizer(wx.VERTICAL)
        self.sizer.Add(self.time_text, 1, wx.ALL | wx.EXPAND, 3)
        self.SetSizer(self.sizer)
        self.update(arrow.utcnow())
    
    def update(self, current_time):
        now = current_time.to(self.tz_id)
        now_text = now.format('YYYY/DDDD HH:mm:ss (UTC ZZ)')
        self.time_text.SetLabel('{:<4s}{}'.format(self.tz_label, now_text))
