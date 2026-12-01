Installation
============

lasio requires Python 3.10 or newer. The best
way to install is using pip.

.. code-block:: bash

    $ pip install lasio

This will make sure that the dependency `numpy`_ is installed as well.

The final version of lasio with Python 2.7 support is v0.26.

There are some other packages which lasio will use to
provide extra functionality if they are installed (`pandas`_,
``pyuchardet`` (provided by Leapfrog), `chardet`_, and `openpyxl`_). I
recommend installing these with:

.. code-block:: bash

    $ pip install "lasio[all]"

lasio is now installed.

Automatic encoding detection prefers ``pyuchardet`` when installed. It is
provided by Leapfrog's dependency build, not PyPI. The ``all`` extra installs
`chardet`_ for standalone use; existing installations of `cChardet`_ also remain
supported as a fallback.

The standalone extra uses chardet 5.x because newer versions misidentify the
Latin-1 encoding fixtures as CP437. This does not change the preference for
``pyuchardet`` in Leapfrog.

To upgrade to the latest PyPI version, use:

.. code-block:: bash

    $ pip install --upgrade lasio

Development version
-------------------

Installing via pip gets the latest release which has been published on
`PyPI <https://pypi.org/project/lasio/>`__. If you want, you can install 
the latest changes from `GitHub`_:

.. code-block:: bash

    $ pip install https://github.com/kinverarity1/lasio/archive/master.zip

.. _numpy: https://numpy.org/
.. _pandas: https://pypi.org/project/pandas/
.. _cChardet: https://github.com/PyYoshi/cChardet
.. _chardet: https://github.com/chardet/chardet
.. _openpyxl: https://openpyxl.readthedocs.io/en/stable/
.. _GitHub: https://github.com/kinverarity1/lasio
