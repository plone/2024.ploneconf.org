"""Init and utils."""
from zope.i18nmessageid import MessageFactory

import logging


__version__ = "1.0.4"

PACKAGE_NAME = "ploneconf"

_ = MessageFactory("ploneconf")

logger = logging.getLogger("ploneconf")
