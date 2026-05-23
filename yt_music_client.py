"""
YT Music Desktop Client
A lightweight cross-platform desktop wrapper for YT Music.

Features:
  - System-tray icon with localized right-click menu
  - Play "My Liked Songs" from tray
  - Last 3 played playlists shown dynamically in tray menu
  - Cross-platform architecture (Windows, Linux, macOS)

Run:  python yt_music_client.py
"""

from src.app import App


def main():
    app = App()
    app.run()


if __name__ == "__main__":
    main()
