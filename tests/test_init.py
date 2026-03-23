import sys
from unittest.mock import AsyncMock, MagicMock
import unittest

# Mock homeassistant before importing the module that uses it
sys.modules["homeassistant"] = MagicMock()
sys.modules["homeassistant.core"] = MagicMock()
sys.modules["homeassistant.config_entries"] = MagicMock()
sys.modules["homeassistant.components"] = MagicMock()
sys.modules["homeassistant.components.http"] = MagicMock()
sys.modules["homeassistant.components.panel_custom"] = MagicMock()
sys.modules["homeassistant.helpers"] = MagicMock()
sys.modules["homeassistant.helpers.update_coordinator"] = MagicMock()
sys.modules["homeassistant.components.bluetooth"] = MagicMock()

import importlib.util
import os

# To handle relative imports, we need to load the module correctly as part of a package
def load_module_as_package(module_name, file_path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module

# Load const first because __init__ depends on it
load_module_as_package("ezbt.const", os.path.join(os.getcwd(), "const.py"))
ezbt = load_module_as_package("ezbt", os.path.join(os.getcwd(), "__init__.py"))

class TestInit(unittest.IsolatedAsyncioTestCase):
    async def test_async_update_options(self):
        """Test async_update_options triggers a reload."""
        hass = MagicMock()
        hass.config_entries = MagicMock()
        hass.config_entries.async_reload = AsyncMock()

        entry = MagicMock()
        entry.entry_id = "test_entry_id"

        await ezbt.async_update_options(hass, entry)

        hass.config_entries.async_reload.assert_called_once_with("test_entry_id")
