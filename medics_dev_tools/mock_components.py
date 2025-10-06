"""
Mock MedICS Components

This module provides mock implementations of MedICS components for testing extensions
without the full MedICS application.
"""

from typing import Optional, Any, Dict, Callable, List
import logging


class MockEventBus:
    """Mock event bus for inter-component communication."""
    
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = {}
        self.logger = logging.getLogger("mock.event_bus")
    
    def emit(self, event_name: str, data: Any = None) -> None:
        """Emit an event to all subscribers."""
        self.logger.debug(f"Event emitted: {event_name}")
        if event_name in self.subscribers:
            for callback in self.subscribers[event_name]:
                try:
                    callback(data)
                except Exception as e:
                    self.logger.error(f"Error in event callback: {e}")
    
    def subscribe(self, event_name: str, callback: Callable) -> None:
        """Subscribe to an event."""
        if event_name not in self.subscribers:
            self.subscribers[event_name] = []
        self.subscribers[event_name].append(callback)
        self.logger.debug(f"Subscribed to event: {event_name}")
    
    def unsubscribe(self, event_name: str, callback: Callable) -> None:
        """Unsubscribe from an event."""
        if event_name in self.subscribers and callback in self.subscribers[event_name]:
            self.subscribers[event_name].remove(callback)
            self.logger.debug(f"Unsubscribed from event: {event_name}")


class MockExtensionManager:
    """Mock extension manager for testing."""
    
    def __init__(self):
        self.extensions = {}
        self.logger = logging.getLogger("mock.extension_manager")
    
    def load_extension(self, name: str) -> bool:
        """Mock extension loading."""
        self.logger.info(f"Mock loading extension: {name}")
        return True
    
    def get_extension(self, name: str) -> Optional[Any]:
        """Get extension by name."""
        return self.extensions.get(name)


class MockLicenseManager:
    """Mock license manager - always returns valid for development."""
    
    def __init__(self):
        self.logger = logging.getLogger("mock.license_manager")
    
    def check_license(self, extension_id: str) -> bool:
        """Always return True for development."""
        self.logger.info(f"Mock license check for {extension_id}: VALID (dev mode)")
        return True
    
    def is_authenticated(self) -> bool:
        """Always return True for development."""
        return True


class MockConfigManager:
    """Mock configuration manager."""
    
    def __init__(self):
        self.config = {
            'theme': 'dark',
            'log_level': 'INFO'
        }
        self.logger = logging.getLogger("mock.config_manager")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value."""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set configuration value."""
        self.config[key] = value
        self.logger.debug(f"Config set: {key} = {value}")


class MockThemeManager:
    """Mock theme manager."""
    
    def __init__(self):
        self.current_theme = 'dark'
        self.logger = logging.getLogger("mock.theme_manager")
    
    def get_theme(self) -> str:
        """Get current theme."""
        return self.current_theme
    
    def set_theme(self, theme: str) -> None:
        """Set theme."""
        self.current_theme = theme
        self.logger.info(f"Theme changed to: {theme}")


# Export all mock components
__all__ = [
    'MockEventBus',
    'MockExtensionManager',
    'MockLicenseManager',
    'MockConfigManager',
    'MockThemeManager'
]
