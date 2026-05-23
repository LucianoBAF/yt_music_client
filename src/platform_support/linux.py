import os

from src.platform_support.base import PlatformHandler


class LinuxPlatformHandler(PlatformHandler):

    def get_system_locale(self) -> str:
        try:
            # Check LANGUAGE first (colon-separated list), then LANG
            lang = os.environ.get("LANGUAGE", "").split(":")[0]
            if not lang:
                lang = os.environ.get("LANG", "en_US.UTF-8")
            # Extract the two-letter code from e.g. "pt_BR.UTF-8"
            return lang.split("_")[0].split(".")[0] or "en"
        except Exception:
            return "en"

    def set_window_icon(self, window, icon_path: str) -> None:
        # TODO: Implement for Linux (GTK/Qt icon setting)
        pass

    def get_webview_backend(self) -> str | None:
        return None  # pywebview uses GTK/WebKit by default on Linux
