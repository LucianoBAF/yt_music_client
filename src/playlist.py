import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ytmusic_data")
RECENT_FILE = os.path.join(DATA_DIR, "recent_playlists.json")

# Liked Songs playlist URL (standard YT Music library liked-songs endpoint)
LIKED_SONGS_URL = "https://music.youtube.com/playlist?list=LM"

JS_GET_PLAYLIST_INFO = """
(function() {
    var header = document.querySelector(
        'ytmusic-detail-header-renderer .title, ' +
        'ytmusic-responsive-header-renderer .title .yt-formatted-string, ' +
        'ytmusic-immersive-header-renderer .title .yt-formatted-string, ' +
        '#header .title yt-formatted-string'
    );
    var name = header ? header.innerText.trim() : null;
    var url = window.location.href;
    if (name && url.includes('playlist')) {
        return JSON.stringify({name: name, url: url});
    }
    return null;
})();
"""


def load_recent() -> list[dict]:
    """Return list of {name, url} dicts, most-recent first."""
    try:
        with open(RECENT_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_recent(recents: list[dict]) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(RECENT_FILE, "w", encoding="utf-8") as f:
        json.dump(recents[:3], f, ensure_ascii=False, indent=2)


def add_recent(name: str, url: str) -> None:
    recents = load_recent()
    recents = [r for r in recents if r.get("url") != url]
    recents.insert(0, {"name": name, "url": url})
    save_recent(recents[:3])
