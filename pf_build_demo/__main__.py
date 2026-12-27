"""Lets ``python -m pf_build_demo`` run the plugin. Nothing to edit here.

The plugin, its flags and ``main`` are in ``pf_build_demo.py``.

Key components:
    - None of its own: it calls ``main``.

Typical usage:
    python -m pf_build_demo --help

Dependencies:
    The package itself.
"""

from __future__ import annotations

import sys

from pf_build_demo.pf_build_demo import main

if __name__ == "__main__":
    # The decorator parses the command line and supplies the three arguments.
    sys.exit(main())  # pylint: disable=no-value-for-parameter
