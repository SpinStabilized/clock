# -*- coding: utf-8 -*-
"""Interface to a JSON based application configuration file.

"""
from __future__ import annotations

import json
import pathlib

from typing import Dict, Optional


class AppConfig:
    """An interface object to the JSON configuration file.

    Parameters
    ----------
    config_file
        A pathlib pointing to the JSON configuration file.
    
    """

    def __init__(self, config_file: Optional(pathlib.Path) = None) -> None:
        if not config_file:
            self.config_file = self.DEFAULT_FILE
        else:
            self.config_file = config_file

        self.configuration = None
        self.read()

    @property
    def DEFAULT_FILE(self) -> pathlib.Path:
        """The default location for the configuration."""
        return pathlib.Path('~/.clock.json').expanduser()

    @property
    def default_config(self) -> Dict:
        """A default configuration skeleton to use if starting from scratch."""
        default_dict = {
            'ui_settings': {
                
            },
            'timezones': [['JST', 'Asia/Tokyo'], ['UTC', 'UTC'], ['ET', 'US/Eastern']]
        }
        return default_dict

    @property
    def timezones(self) -> List:
        return self.configuration['timezones']

    def read(self) -> None:
        """Open and read the configuration in from the JSON file.

        """
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                self.configuration = json.load(f)
        else:
            self.configuration = self.default_config
            self.write()

    def write(self) -> None:
        """Open and write the current configuration information to the JSON file.

        """
        if not self.configuration:
            self.configuration = self.default_config
        with open(self.config_file, 'w') as f:
            json.dump(self.configuration, f, sort_keys=False, indent=4)
