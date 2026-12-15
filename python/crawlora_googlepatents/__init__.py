"""Typed Google Patents client for the Crawlora hosted API."""

from .platform import GooglePatentsClient, AsyncGooglePatentsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = GooglePatentsClient
AsyncClient = AsyncGooglePatentsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Google Patents'
PLATFORM = 'googlepatents'
CONTRACT_REVISION = 'sha256:990b2a1f0c7e633ab3f69d67ea1f25d99d31199150de00119632eb5e4474ea8e'

__all__ = [
    "GooglePatentsClient", "AsyncGooglePatentsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
