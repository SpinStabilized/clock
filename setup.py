"""
Build script for Clock.app using py2app.

Usage:
    uv run python setup.py py2app       # full application bundle
    uv run python setup.py py2app -A    # alias build that links to the source
"""

from py2app.build_app import py2app as _py2app
from setuptools import setup


class py2app(_py2app):
    """py2app command that ignores dependencies read from pyproject.toml.

    setuptools copies ``[project].dependencies`` from pyproject.toml into
    ``install_requires``, which py2app refuses to accept. Dependencies are
    managed by uv, so clear them before py2app checks.
    """

    def finalize_options(self):
        self.distribution.install_requires = [] # pyright: ignore[reportAttributeAccessIssue]
        super().finalize_options()


APP = ['Clock.py']
DATA_FILES = []
OPTIONS = {
    'iconfile': 'resources/clock.icns',
    'plist': {
        'CFBundleShortVersionString': '0.2.1',
        'CFBundleIdentifier': 'gov.nasa.xrism.Clock',
    },
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    cmdclass={'py2app': py2app},
)