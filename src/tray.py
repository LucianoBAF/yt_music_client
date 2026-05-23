import json
import logging
import time

import pystray

from src.i18n import t
from src.playlist import LIKED_SONGS_URL, load_recent

logger = logging.getLogger(__name__)

JS_NAVIGATE = 'window.location.href = "{url}";'


class TrayManager:
    """Manages the system tray icon and its context menu."""

    def __init__(self, icon_image, window_ref):
        """
        Args:
            icon_image: PIL Image for the tray icon.
            window_ref: callable returning the current webview window (or None).
        """
        self._icon_image = icon_image
        self._get_window = window_ref
        self._tray: pystray.Icon | None = None

    def run(self):
        """Start the tray icon (blocking — run in a daemon thread)."""
        self._tray = pystray.Icon(
            name="YT Music Client",
            icon=self._icon_image,
            title="YT Music Client",
            menu=pystray.Menu(self._build_menu_items),
        )
        self._tray.run()

    def stop(self):
        if self._tray:
            self._tray.stop()

    def _build_menu_items(self):
        """Build the tray context menu (called on every right-click)."""
        items: list[pystray.MenuItem] = []
        recents = None

        try:
            recents = load_recent()
            if recents:
                seen_urls: set[str] = set()
                for entry in recents[:3]:
                    url = entry.get("url")
                    if not url or url in seen_urls:
                        continue
                    seen_urls.add(url)
                    items.append(
                        pystray.MenuItem(
                            entry.get("name", "Unknown"),
                            self._make_navigate_callback(url),
                        )
                    )
        except Exception:
            logger.exception("Error loading recent playlists for tray menu | recents=%s", recents)

        if not items:
            items.append(
                pystray.MenuItem(t("tray.no_recent_playlists"), None, enabled=False)
            )

        items.append(pystray.Menu.SEPARATOR)
        items.append(pystray.MenuItem(t("tray.play_liked_songs"), self._on_play_liked))
        items.append(pystray.Menu.SEPARATOR)
        items.append(pystray.MenuItem(t("tray.open"), self._on_open, default=True))
        items.append(pystray.MenuItem(t("tray.exit"), self._on_exit))

        return tuple(items)

    def _on_open(self, icon, item):
        window = self._get_window()
        if window:
            window.show()
            window.restore()

    def _on_exit(self, icon, item):
        import os
        self.stop()
        window = self._get_window()
        if window:
            window.destroy()
        os._exit(0)

    def _on_play_liked(self, icon, item):
        window = self._get_window()
        if window:
            window.show()
            window.restore()
            window.evaluate_js(JS_NAVIGATE.format(url=LIKED_SONGS_URL))

    def _make_navigate_callback(self, url: str):
        def callback(icon, item):
            window = self._get_window()
            if window:
                window.show()
                window.restore()
                window.evaluate_js(JS_NAVIGATE.format(url=url))
        return callback
