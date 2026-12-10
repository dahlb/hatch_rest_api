"""Keep this package importable when awscrt's modules come from two versions.

awsiotsdk pins an exact awscrt, so installing it can replace awscrt on disk while
the interpreter is already running. Modules that were imported before the swap,
such as ``awscrt.io``, stay resident from the old version, while ones imported
afterwards, such as ``awscrt.mqtt``, load from the new one.

awscrt 0.37.0 moved ``ExponentialBackoffJitterMode`` from ``awscrt.mqtt5`` to
``awscrt.io``, and its newer modules import it from there. A new ``awscrt.mqtt``
over an old resident ``awscrt.io`` therefore fails at import time::

    ImportError: cannot import name 'ExponentialBackoffJitterMode' from 'awscrt.io'

That breaks ``import hatch_rest_api`` itself, so Home Assistant reports the
integration's config flow as an invalid handler until it restarts.

``hatch_rest_api/__init__.py`` imports this module before anything that imports
``awscrt.mqtt`` or ``awsiot``, so the missing name is in place before they need it.
Nothing changes on a consistent install.
"""

from enum import IntEnum
import logging
import sys

from awscrt import io

_LOGGER = logging.getLogger(__name__)

_JITTER_MODE = "ExponentialBackoffJitterMode"


class ExponentialBackoffJitterMode(IntEnum):
    """Mirror of ``awscrt.io.ExponentialBackoffJitterMode``, values included.

    Only used when the resident ``awscrt.io`` predates the enum and no resident
    ``awscrt.mqtt5`` offers its own copy.
    """

    DEFAULT = 0
    NONE = 1
    FULL = 2
    DECORRELATED = 3


def ensure_exponential_backoff_jitter_mode() -> bool:
    """Give a resident pre-0.37 ``awscrt.io`` the enum newer modules import from it.

    Prefers the enum from an ``awscrt.mqtt5`` that is already loaded, which is
    where pre-0.37 awscrt defined it, so both halves share one class. Never
    imports ``awscrt.mqtt5`` itself: in the skewed state, its copy on disk is
    the new one, which would fail the same way.

    Returns whether ``awscrt.io`` was patched.
    """
    if hasattr(io, _JITTER_MODE):
        return False
    jitter_mode = getattr(sys.modules.get("awscrt.mqtt5"), _JITTER_MODE, None)
    if jitter_mode is None:
        jitter_mode = ExponentialBackoffJitterMode
    setattr(io, _JITTER_MODE, jitter_mode)
    _LOGGER.warning(
        "awscrt.io has no %s, so awscrt's modules are not all from the same version. "
        "Added it so newer awscrt modules can load; restart to load a consistent awscrt.",
        _JITTER_MODE,
    )
    return True


ensure_exponential_backoff_jitter_mode()
