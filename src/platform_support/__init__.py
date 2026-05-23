import sys

from src.platform_support.base import PlatformHandler


def get_platform_handler() -> PlatformHandler:
    """Factory: return the appropriate platform handler for the current OS."""
    if sys.platform == "win32":
        from src.platform_support.windows import WindowsPlatformHandler
        return WindowsPlatformHandler()
    elif sys.platform == "darwin":
        from src.platform_support.macos import MacOSPlatformHandler
        return MacOSPlatformHandler()
    else:
        from src.platform_support.linux import LinuxPlatformHandler
        return LinuxPlatformHandler()
