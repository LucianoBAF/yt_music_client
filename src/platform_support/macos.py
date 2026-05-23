import subprocess

from src.platform_support.base import PlatformHandler


class MacOSPlatformHandler(PlatformHandler):

    def get_system_locale(self) -> str:
        try:
            result = subprocess.run(
                ["defaults", "read", "-g", "AppleLocale"],
                capture_output=True, text=True, timeout=5
            )
            # Output is like "en_US" or "pt_BR"
            locale_str = result.stdout.strip()
            return locale_str.split("_")[0] or "en"
        except Exception:
            return "en"

    def set_window_icon(self, window, icon_path: str) -> None:
        # macOS uses the app bundle icon; no runtime override needed
        pass

    def get_webview_backend(self) -> str | None:
        return None  # pywebview uses WebKit by default on macOS
