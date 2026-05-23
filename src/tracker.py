import json
import logging
import time
import threading

from src.playlist import JS_GET_PLAYLIST_INFO, add_recent

logger = logging.getLogger(__name__)


class PlaylistTracker:
    """Background thread that tracks which playlists the user visits."""

    def __init__(self, window_ref):
        """
        Args:
            window_ref: callable returning the current webview window (or None).
        """
        self._get_window = window_ref
        self._thread: threading.Thread | None = None

    def start(self):
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def _loop(self):
        last_url = None
        while True:
            time.sleep(3)
            result = None
            info = None
            try:
                window = self._get_window()
                if window is None:
                    continue
                result = window.evaluate_js(JS_GET_PLAYLIST_INFO)
                if result:
                    if isinstance(result, str):
                        info = json.loads(result)
                    elif isinstance(result, dict):
                        info = result
                    else:
                        continue
                    url = info.get("url")
                    name = info.get("name")
                    if name and url and url != last_url:
                        add_recent(name, url)
                        last_url = url
                else:
                    last_url = None
            except Exception:
                logger.exception(
                    "Playlist tracker error | result_type=%s result=%s info=%s",
                    type(result).__name__, result, info,
                )
