import json
import os
import sys
from functools import lru_cache

from src.platform_support import get_platform_handler

# When bundled by PyInstaller, data files are extracted to sys._MEIPASS
_BASE_DIR = getattr(sys, '_MEIPASS', os.path.dirname(__file__))
_LOCALES_DIR = os.path.join(_BASE_DIR, "src", "locales") if hasattr(sys, '_MEIPASS') else os.path.join(os.path.dirname(__file__), "locales")


@lru_cache(maxsize=1)
def _detect_locale() -> str:
    """Detect the system UI language and return a two-letter code."""
    handler = get_platform_handler()
    return handler.get_system_locale()


@lru_cache(maxsize=1)
def _load_strings(lang: str) -> dict[str, str]:
    """Load the translation strings for the given language code."""
    path = os.path.join(_LOCALES_DIR, f"{lang}.json")
    if not os.path.exists(path):
        path = os.path.join(_LOCALES_DIR, "en.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def t(key: str) -> str:
    """Translate a key to the system language. Falls back to English."""
    lang = _detect_locale()
    strings = _load_strings(lang)
    if key in strings:
        return strings[key]
    # Fallback to English if key not found in current language
    if lang != "en":
        en_strings = _load_strings("en")
        return en_strings.get(key, key)
    return key
