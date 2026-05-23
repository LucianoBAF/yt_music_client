import json
import os
import sys


def _resolve_data_dir() -> str:
    app_name = "yt_music_client"

    if sys.platform.startswith("win"):
        base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
        return os.path.join(base, "YTMusicClient")

    if sys.platform == "darwin":
        return os.path.join(
            os.path.expanduser("~"), "Library", "Application Support", app_name
        )

    xdg = os.environ.get("XDG_DATA_HOME")
    if xdg:
        return os.path.join(xdg, app_name)
    return os.path.join(os.path.expanduser("~/.local/share"), app_name)


DATA_DIR = _resolve_data_dir()
RECENT_FILE = os.path.join(DATA_DIR, "recent_playlists.json")

# Liked Songs playlist URL (standard YT Music library liked-songs endpoint)
LIKED_SONGS_URL = "https://music.youtube.com/playlist?list=LM"

JS_GET_PLAYLIST_INFO = r"""
(function() {
    function textFrom(sel) {
        var el = document.querySelector(sel);
        return el && el.textContent ? el.textContent.trim() : null;
    }

    var url = window.location.href;

    /* Extract list= parameter from any page (playlist or watch) */
    var m = url.match(/[?&]list=([^&]+)/);
    if (!m) return null;

    var listId = m[1];
    var playlistUrl = 'https://music.youtube.com/playlist?list=' + listId;
    var name = null;

    /* 1. Playlist-page header selectors */
    name =
        textFrom('ytmusic-detail-header-renderer .title') ||
        textFrom('ytmusic-responsive-header-renderer .title .yt-formatted-string') ||
        textFrom('ytmusic-immersive-header-renderer .title .yt-formatted-string') ||
        textFrom('#header .title yt-formatted-string') ||
        textFrom('h1.title') ||
        null;

    /* 2. Watch page: queue/player panel selectors */
    if (!name) {
        name =
            textFrom('ytmusic-player-queue-header .content-info-wrapper .title') ||
            textFrom('ytmusic-player-queue-header .song-title') ||
            textFrom('#tab-renderer[page-type="MUSIC_PAGE_TYPE_QUEUE"] .title') ||
            null;
    }

    /* 3. Watch page: find a link pointing to this playlist's page */
    if (!name) {
        var el = document.querySelector('a[href*="/playlist?list=' + listId + '"]');
        if (el && el.textContent) {
            var t = el.textContent.trim();
            if (t.length > 1 && t.length < 120) name = t;
        }
    }

    /* 4. Fallback: document.title on /playlist pages, skip if a song title is showing */
    if (!name && url.indexOf('/playlist') !== -1 && document.title) {
        var songInTitle = false;
        try {
            var meta = navigator.mediaSession && navigator.mediaSession.metadata;
            if (meta && meta.title && document.title.indexOf(meta.title) !== -1) {
                songInTitle = true;
            }
        } catch(e) {}

        if (!songInTitle) {
            var cleaned = document.title.replace(/\s*[-\u2013]\s*YouTube\s+Music\s*$/i, '').trim();
            if (cleaned && !/^YouTube\s+Music$/i.test(cleaned)) {
                name = cleaned;
            }
        }
    }

    /* Always return URL info; name may be null so Python can try oEmbed */
    if (name && /^YouTube\s+Music$/i.test(name)) name = null;

    return JSON.stringify({name: name, url: playlistUrl, listId: listId});
})();
"""


def load_recent() -> list[dict]:
    """Return list of {name, url} dicts, most-recent first."""
    try:
        with open(RECENT_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception:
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
