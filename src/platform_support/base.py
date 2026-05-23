from abc import ABC, abstractmethod


class PlatformHandler(ABC):
    """Abstract base class for platform-specific operations."""

    @abstractmethod
    def get_system_locale(self) -> str:
        """Return the system UI language as a two-letter code (e.g. 'en', 'es')."""
        ...

    @abstractmethod
    def set_window_icon(self, window, icon_path: str) -> None:
        """Set the native window icon using platform-specific APIs."""
        ...

    @abstractmethod
    def get_webview_backend(self) -> str | None:
        """Return the preferred webview backend for this platform, or None for default."""
        ...
