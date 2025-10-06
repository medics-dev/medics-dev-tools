# MedICS Development Tools

Professional mock environment and testing utilities for MedICS extension development.

## Overview

`medics-dev-tools` provides a complete mock environment for testing MedICS extensions without requiring the full MedICS application. This package simulates the MedICS application context and component managers, allowing developers to focus on building extensions.

## Features

- ✅ **Mock Application Context** - Simulates MedICS app context
- ✅ **Mock Component Managers** - Extension, License, Config, Theme managers
- ✅ **Event Bus System** - Inter-component communication
- ✅ **No License Requirements** - Always returns valid for development
- ✅ **Easy Integration** - Simple import and use

## Installation

### From PyPI (when published)
```bash
pip install medics-dev-tools
```

### From Source
```bash
git clone https://github.com/medics-dev/medics-dev-tools.git
cd medics-dev-tools
pip install -e .
```

## Quick Start

```python
from medics_dev_tools import MockAppContext

# Create mock app context
app_context = MockAppContext()

# Use in your extension
class MyExtension(BaseExtension):
    def __init__(self):
        super().__init__(extension_name="MyExtension", author_name="Me")
    
    def create_widget(self, parent=None, **kwargs):
        # Use app_context just like in real MedICS
        self.app_context.show_message("Hello", "Extension loaded!")
        return MyWidget(parent, self.app_context)
```

## Components

### MockAppContext

The main class that simulates the MedICS application context.

```python
from medics_dev_tools import MockAppContext

app_context = MockAppContext(main_window=None)

# Available methods
app_context.show_message(title, message)
app_context.show_error(title, message)
app_context.show_warning(title, message)
app_context.get_theme()  # Returns 'dark' or 'light'
app_context.get_component(name)  # Get mock components
```

### Mock Components

- **MockEventBus** - Event communication system
- **MockExtensionManager** - Extension management
- **MockLicenseManager** - License validation (always valid in dev)
- **MockConfigManager** - Configuration management
- **MockThemeManager** - Theme management

## Usage in Tests

```python
from medics_dev_tools import MockAppContext
from my_extension import MyExtension

def test_extension():
    # Create mock context
    app_context = MockAppContext()
    
    # Create extension
    extension = MyExtension()
    extension.set_app_context(app_context)
    
    # Initialize
    assert extension.initialize()
    
    # Create widget
    widget = extension.create_widget()
    assert widget is not None
    
    # Cleanup
    extension.cleanup()
```

## API Reference

### MockAppContext

#### Methods

- `__init__(main_window=None)` - Initialize mock app context
- `get_component(name: str) -> Optional[Any]` - Get a mock component
- `show_message(title: str, message: str)` - Show info message
- `show_error(title: str, message: str)` - Show error message
- `show_warning(title: str, message: str)` - Show warning message
- `get_theme() -> str` - Get current theme ('dark' or 'light')
- `set_theme(theme: str)` - Set theme

#### Properties

- `main_window` - Main window reference (optional)
- `event_bus` - Mock event bus instance
- `_components` - Dictionary of mock components

### MockEventBus

#### Methods

- `emit(event_name: str, data: Any = None)` - Emit an event
- `subscribe(event_name: str, callback: Callable)` - Subscribe to event
- `unsubscribe(event_name: str, callback: Callable)` - Unsubscribe from event

### MockExtensionManager

#### Methods

- `load_extension(name: str) -> bool` - Mock extension loading
- `get_extension(name: str) -> Optional[Any]` - Get extension by name

### MockLicenseManager

#### Methods

- `check_license(extension_id: str) -> bool` - Always returns True
- `is_authenticated() -> bool` - Always returns True

### MockConfigManager

#### Methods

- `get(key: str, default: Any = None) -> Any` - Get config value
- `set(key: str, value: Any)` - Set config value

### MockThemeManager

#### Methods

- `get_theme() -> str` - Get current theme
- `set_theme(theme: str)` - Set theme

## Development

### Project Structure

```
medics-dev-tools/
├── medics_dev_tools/
│   ├── __init__.py
│   ├── mock_app_context.py
│   ├── mock_components.py
│   └── version.py
├── tests/
│   └── test_mock_components.py
├── setup.py
├── README.md
├── LICENSE
└── .gitignore
```

### Running Tests

```bash
pip install pytest
pytest tests/
```

## Requirements

- Python 3.8+
- PySide6 >= 6.5.0

## License

MIT License - See LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

- **Documentation**: [GitHub Wiki](https://github.com/medics-dev/medics-dev-tools/wiki)
- **Issues**: [GitHub Issues](https://github.com/medics-dev/medics-dev-tools/issues)
- **Discussions**: [GitHub Discussions](https://github.com/medics-dev/medics-dev-tools/discussions)

## Related Projects

- [MedICS Extension Base](https://github.com/medics-dev/MedICS_Extension_Base) - Base classes for MedICS extensions
- [MedICS](https://github.com/Yukun-Guo/MedICS) - Main MedICS application

## Changelog

### Version 1.0.0 (2025-10-06)
- Initial release
- Mock application context
- Mock component managers
- Event bus system
- Complete testing utilities

---

**Made with ❤️ for MedICS extension developers**
