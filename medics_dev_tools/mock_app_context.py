"""
Mock Application Context

This module provides a mock implementation of the MedICS application context
for testing extensions in a development environment.
"""

from typing import Optional, Any
from PySide6.QtWidgets import QMainWindow, QMessageBox
import logging

from .mock_components import (
    MockEventBus,
    MockExtensionManager,
    MockLicenseManager,
    MockConfigManager,
    MockThemeManager
)


class MockAppContext:
    """
    Mock application context for extension development and testing.
    
    This provides the same interface as the real MedICS app context,
    but with simplified implementations suitable for testing.
    """
    
    def __init__(self, main_window: Optional[QMainWindow] = None):
        """
        Initialize mock app context.
        
        Args:
            main_window: Main window reference (optional)
        """
        self.main_window = main_window
        self.logger = logging.getLogger("mock.app_context")
        
        # Initialize mock components
        self.event_bus = MockEventBus()
        self._components = {
            'extension_manager': MockExtensionManager(),
            'license_manager': MockLicenseManager(),
            'config_manager': MockConfigManager(),
            'theme_manager': MockThemeManager()
        }
        
        self.logger.info("Mock app context initialized")
    
    def get_component(self, component_name: str) -> Optional[Any]:
        """
        Get a component by name.
        
        Args:
            component_name: Name of the component to retrieve
            
        Returns:
            Component instance or None if not found
        """
        component = self._components.get(component_name)
        if component is None:
            self.logger.warning(f"Component not found: {component_name}")
        return component
    
    def show_message(self, title: str, message: str) -> None:
        """
        Show an information message.
        
        Args:
            title: Message box title
            message: Message content
        """
        self.logger.info(f"Message: {title} - {message}")
        if self.main_window:
            QMessageBox.information(self.main_window, title, message)
    
    def show_error(self, title: str, message: str) -> None:
        """
        Show an error message.
        
        Args:
            title: Message box title
            message: Error message content
        """
        self.logger.error(f"Error: {title} - {message}")
        if self.main_window:
            QMessageBox.critical(self.main_window, title, message)
    
    def show_warning(self, title: str, message: str) -> None:
        """
        Show a warning message.
        
        Args:
            title: Message box title
            message: Warning message content
        """
        self.logger.warning(f"Warning: {title} - {message}")
        if self.main_window:
            QMessageBox.warning(self.main_window, title, message)
    
    def get_theme(self) -> str:
        """
        Get current theme.
        
        Returns:
            Theme name ('dark' or 'light')
        """
        theme_manager = self.get_component('theme_manager')
        return theme_manager.get_theme() if theme_manager else 'dark'
    
    def set_theme(self, theme: str) -> None:
        """
        Set application theme.
        
        Args:
            theme: Theme name ('dark' or 'light')
        """
        theme_manager = self.get_component('theme_manager')
        if theme_manager:
            theme_manager.set_theme(theme)


# Export the mock app context
__all__ = ['MockAppContext']
