# -*- coding: utf-8 -*-
"""Defines the application GUI panel for display of time.

"""
from __future__ import annotations

import arrow
import logging

from PyQt5.QtWidgets import QHBoxLayout, QLabel, QWidget
from PyQt5.QtGui import QFont
from typing import Dict, List

class TimeDisplay(QWidget):
    """Defines the application GUI panel for display of the time.

    Parameters
    ----------
    tz_info : list
        Information on the timezone for this display.
    *args
        Variable length argument list.
    **kwargs
        Arbitrary keyword arguments.

    Notes
    -----
    All positional arguments and keyword arguments for the parent class are
    passed to the parent's ``__init__()`` class.

    """

    def __init__(self, tz_info:list, *args, **kwargs) -> None:
        super(TimeDisplay, self).__init__(*args, **kwargs)
        
        layout: QHBoxLayout = QHBoxLayout()
        self.tz_label: str = tz_info[0]
        self.tz_id: str = tz_info[1]

        self.time_text: QLabel = QLabel('Foo', self)
        self.time_text.setFont(QFont('Courier New', 30))
        layout.addWidget(self.time_text)
        layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(layout)
        self.update(arrow.utcnow())
    
    def update(self, current_time):
        """Called with the current time to update the display.
        
        """
        now_text = current_time.to(self.tz_id).format('YYYY/MM/DD HH:mm:ss (UTC ZZ)')
        updated_text = '{:<4s}{}'.format(self.tz_label, now_text)
        self.time_text.setText(updated_text)
