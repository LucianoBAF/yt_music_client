import logging
import os
import sys
import threading

import webview
from PIL import Image

from src.playlist import DATA_DIR
from src.platform_support import get_platform_handler
from src.tray import TrayManager
from src.tracker import PlaylistTracker

_BASE_DIR = getattr(sys, '_MEIPASS', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ICON_PATH = os.path.join(_BASE_DIR, "assets", "icon.ico")
YTM_URL = "https://music.youtube.com"


class App:
    """Main application: wires together the window, tray, and background services."""

    def __init__(self):
        self._window: webview.Window | None = None
        self._platform = get_platform_handler()
        self._tray: TrayManager | None = None
        self._tracker: PlaylistTracker | None = None

    def run(self):
        self._setup_logging()

        # System tray (runs in its own daemon thread)
        icon_image = Image.open(ICON_PATH)
        self._tray = TrayManager(icon_image, self._get_window)
        tray_thread = threading.Thread(target=self._tray.run, daemon=True)
        tray_thread.start()

        # Create the webview window
        self._window = webview.create_window(
            title="YT Music Client",
            url=YTM_URL,
            width=1280,
            height=800,
            min_size=(800, 600),
            text_select=True,
            on_top=False,
        )

        self._window.events.closing += self._on_closing
        self._window.events.loaded += self._on_loaded

        # Playlist tracker
        self._tracker = PlaylistTracker(self._get_window)
        self._tracker.start()

        # Start webview (blocking)
        webview.start(private_mode=False, storage_path=DATA_DIR)

        # Cleanup on exit
        if self._tray:
            self._tray.stop()
        os._exit(0)

    @staticmethod
    def _setup_logging():
        os.makedirs(DATA_DIR, exist_ok=True)
        log_path = os.path.join(DATA_DIR, "app.log")
        logging.basicConfig(
            filename=log_path,
            level=logging.ERROR,
            format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        )

    def _get_window(self):
        return self._window

    def _on_loaded(self):
        self._platform.set_window_icon(self._window, ICON_PATH)

    def _on_closing(self):
        """Minimize to tray instead of quitting."""
        if self._window:
            self._window.hide()
        return False
