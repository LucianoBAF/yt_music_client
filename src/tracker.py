import json
import time
import threading

from src.playlist import JS_GET_PLAYLIST_INFO, add_recent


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
        while True:
            time.sleep(5)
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
                    if info.get("name") and info.get("url"):
                        add_recent(info["name"], info["url"])
            except Exception:
                pass
