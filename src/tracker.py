import json
import logging
import time
import threading
import urllib.request

from src.playlist import JS_GET_PLAYLIST_INFO, add_recent, load_recent

logger = logging.getLogger(__name__)

_OEMBED_URL = (
    "https://www.youtube.com/oembed"
    "?url=https://www.youtube.com/playlist?list={list_id}&format=json"
)


class PlaylistTracker:
    """Background thread that tracks which playlists the user visits."""

    def __init__(self, window_ref):
        """
        Args:
            window_ref: callable returning the current webview window (or None).
        """
        self._get_window = window_ref
        self._thread: threading.Thread | None = None
        self._name_cache: dict[str, str] = {}

    def start(self):
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def _resolve_name(self, list_id: str, url: str) -> str | None:
        """Try to resolve a playlist name: cache → existing recents → oEmbed."""
        if list_id in self._name_cache:
            return self._name_cache[list_id]

        # Check if we already saved this playlist with a name
        for entry in load_recent():
            if entry.get("url") == url and entry.get("name"):
                self._name_cache[list_id] = entry["name"]
                return entry["name"]

        # Try YouTube oEmbed API (works for PL-type playlists)
        try:
            req = urllib.request.Request(
                _OEMBED_URL.format(list_id=list_id),
                headers={"User-Agent": "Mozilla/5.0"},
            )
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read())
                name = data.get("title")
                if name:
                    self._name_cache[list_id] = name
                    return name
        except Exception:
            pass

        return None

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
                if not result:
                    last_url = None
                    continue

                if isinstance(result, str):
                    info = json.loads(result)
                elif isinstance(result, dict):
                    info = result
                else:
                    continue

                url = info.get("url")
                list_id = info.get("listId")
                name = info.get("name")

                if not url or url == last_url:
                    if url:
                        last_url = url
                    continue

                # JS found a name — use it directly
                if name:
                    self._name_cache[list_id] = name
                    add_recent(name, url)
                    last_url = url
                    continue

                # No name from JS — try to resolve it
                if list_id:
                    name = self._resolve_name(list_id, url)

                if name:
                    add_recent(name, url)

                last_url = url

            except Exception:
                logger.exception(
                    "Playlist tracker error | result_type=%s result=%s info=%s",
                    type(result).__name__ if result else "None", result, info,
                )
