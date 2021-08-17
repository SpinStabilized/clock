####################
Multi-Timezone Clock
####################

An application to show the time in multiple timezones. It is built in Python
using the PyQt5_ GUI framework.

Development Environment
***********************

The source tree is built around the pipenv_ tool and uses the PyQt5_ GUI
framework. In an OS X build environment, I recommend use of the homebrew_
package manager version of Python and pipenv_. The pipenv_ will need to be told
to use the "framework" version of tools. If you have pipenv_ available on your
system you can simply run:

.. code-block:: bash

    % PYTHON_CONFIGURE_OPTS="--enable-framework" pipenv --python 3.9
    % pipenv install

This will auto-configure a Python virtual environment and install all external
dependencies into the virtual environment. From there, you can simply run the
application within the virtual environment:

.. code-block:: bash

    % pipenv run python Clock.py

or, you can enter a shell within the virtual environment and execute from within
the shell:

.. code-block:: bash

    % pipenv shell
    % python Clock.py

If you enter the pipenv shell, you can leave the shell with ``exit``:

.. code-block:: bash

    % exit

For more information on the framework_ build requirement see this ``pyinstaller``
issue on GitHub.

Application Build Environment
*****************************

The application is built with py2app_ packaging system. When the pipenv_
environment is established in the development environment as defined above, the
requirements for py2app_ will also be installed. From within the pipenv_
environment, you can build the app for local testing with:

.. code-block:: bash

    % python setup.py py2app -A

This will build an OS X Application package in the ``./dist`` directory that
does not include all of the modules and only references them in build
environment. This version builds very quickly and can be launched by:

.. code-block:: bash

    % ./dist/Clock.app/Contents/MacOS/Clock

When ready to test and distribute the final app, the application is built with:

.. code-block:: bash

    % python setup.py py2app

This will create a full-fledged OS X application in the ``./dist`` directory
that can be run as a normal OS X app and installed in an ``Applications``
directory or even executed from the ``~/Desktop`` directory.

Open Issues
***********

* TBD

Coding Conventions
******************

The source code is built for Python 3 and includes type annotations and type
hinting. Documentation mostly follows the numpy_ style conventions.

Authors
*******

Created By: Brian McLaughlin `brian.j.mclaughlin@nasa.gov <brian.j.mclaughlin@nasa.gov>`_


.. _PyQt5: <https://pypi.org/project/PyQt5/>
.. _pipenv: <https://pipenv.pypa.io/>
.. _homebrew: <https://brew.sh/>
.. _py2app: <https://py2app.readthedocs.io/en/latest/>
.. _numpy: <https://sphinxcontrib-napoleon.readthedocs.io/en/latest/example_numpy.html>
.. _framework: <https://github.com/pyenv/pyenv/issues/1095>
