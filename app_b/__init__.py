"""app_b package exports for the Monitor UI.

Legacy code expected `AppB`; the UI class was renamed to `MonitorUI`.
Provide both names so imports like `from app_b import AppB` still work.
"""
from .gui import MonitorUI

# Backwards compatibility alias
AppB = MonitorUI

__all__ = ["MonitorUI", "AppB"]
