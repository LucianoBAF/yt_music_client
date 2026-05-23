import ctypes
import os

from src.platform_support.base import PlatformHandler

# Windows locale ID to language code mapping (common languages)
_LCID_TO_LANG = {
    0x0409: "en",  # English (US)
    0x0809: "en",  # English (UK)
    0x0C09: "en",  # English (Australia)
    0x0407: "de",  # German
    0x040C: "fr",  # French
    0x0410: "it",  # Italian
    0x0C0A: "es",  # Spanish (Modern)
    0x040A: "es",  # Spanish (Traditional)
    0x0416: "pt",  # Portuguese (Brazil)
    0x0816: "pt",  # Portuguese (Portugal)
    0x0411: "ja",  # Japanese
    0x0412: "ko",  # Korean
    0x0804: "zh",  # Chinese (Simplified)
    0x0404: "zh",  # Chinese (Traditional)
    0x0419: "ru",  # Russian
    0x0413: "nl",  # Dutch
    0x041D: "sv",  # Swedish
    0x0414: "nb",  # Norwegian (Bokmål)
    0x0406: "da",  # Danish
    0x040B: "fi",  # Finnish
    0x0415: "pl",  # Polish
    0x0405: "cs",  # Czech
    0x040E: "hu",  # Hungarian
    0x0422: "uk",  # Ukrainian
    0x041F: "tr",  # Turkish
    0x0408: "el",  # Greek
    0x040D: "he",  # Hebrew
    0x0401: "ar",  # Arabic
    0x0439: "hi",  # Hindi
    0x041E: "th",  # Thai
    0x042A: "vi",  # Vietnamese
    0x0421: "id",  # Indonesian
    0x043E: "ms",  # Malay
    0x0418: "ro",  # Romanian
    0x0402: "bg",  # Bulgarian
    0x041A: "hr",  # Croatian
    0x0424: "sl",  # Slovenian
    0x0403: "ca",  # Catalan
}


class WindowsPlatformHandler(PlatformHandler):

    def get_system_locale(self) -> str:
        try:
            lcid = ctypes.windll.kernel32.GetUserDefaultUILanguage()
            return _LCID_TO_LANG.get(lcid, "en")
        except Exception:
            return "en"

    def set_window_icon(self, window, icon_path: str) -> None:
        try:
            if not os.path.exists(icon_path):
                return

            WM_SETICON = 0x0080
            ICON_SMALL = 0
            ICON_BIG = 1
            IMAGE_ICON = 1
            LR_LOADFROMFILE = 0x0010
            LR_DEFAULTSIZE = 0x0040

            user32 = ctypes.windll.user32
            hwnd = user32.FindWindowW(None, window.title)
            if not hwnd:
                return

            h_icon_sm = user32.LoadImageW(
                0, icon_path, IMAGE_ICON, 16, 16, LR_LOADFROMFILE
            )
            if h_icon_sm:
                user32.SendMessageW(hwnd, WM_SETICON, ICON_SMALL, h_icon_sm)

            h_icon_lg = user32.LoadImageW(
                0, icon_path, IMAGE_ICON, 0, 0, LR_LOADFROMFILE | LR_DEFAULTSIZE
            )
            if h_icon_lg:
                user32.SendMessageW(hwnd, WM_SETICON, ICON_BIG, h_icon_lg)
        except Exception:
            pass

    def get_webview_backend(self) -> str | None:
        return None  # pywebview uses EdgeChromium (WebView2) by default on Windows
