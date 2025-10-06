"""
MedICS Development Tools

Professional mock environment and testing utilities for MedICS extension development.
"""

from .mock_app_context import MockAppContext
from .mock_components import (
    MockEventBus,
    MockExtensionManager,
    MockLicenseManager,
    MockConfigManager,
    MockThemeManager
)
from .version import __version__, __author__, __license__, __description__

__all__ = [
    'MockAppContext',
    'MockEventBus',
    'MockExtensionManager',
    'MockLicenseManager',
    'MockConfigManager',
    'MockThemeManager',
    '__version__',
    '__author__',
    '__license__',
    '__description__'
]
