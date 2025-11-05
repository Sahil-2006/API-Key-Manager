"""app_a package exports for the Vault UI.

Legacy code expected `AppA`; the UI class was renamed to `VaultUI`.
Provide both names so imports like `from app_a import AppA` still work.
"""
from .gui import VaultUI

# Backwards compatibility alias
AppA = VaultUI

__all__ = ["VaultUI", "AppA"]
