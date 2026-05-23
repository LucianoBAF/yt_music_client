# YT Music Desktop Client

A lightweight cross-platform desktop client for YT Music.

Created by [LucianoBAF](https://github.com/LucianoBAF)

## Features

- Native desktop window wrapping YT Music
- System tray icon with right-click context menu
- Quick access to Liked Songs
- Quick access to Last 3 played playlists
- Localization
- Minimized mode (hides window, shows only tray icon)

## Supported Platforms

- **Windows** (fully supported)
- **Linux** (planned)
- **macOS** (planned)

## Requirements

- Python 3.10+
- pip

## Installation

Simply download and run YTMusicClient.exe from the releases page.

If you want to build it yourself or run from source, follow these steps:

```bash
# Clone the repository
git clone https://github.com/LucianoBAF/yt_music_client.git
cd yt_music_client

# Create a virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python yt_music_client.py
```

## Supported Languages (tray menu)

English, Spanish, Portuguese, French, German, Italian, Japanese, Korean, Chinese, Russian, Dutch, Turkish, Polish.

To add a new language, create a JSON file in `src/locales/` following the same key structure as `en.json`.

## Project Structure

```
├── yt_music_client.py          # Entry point
├── assets/
│   └── icon.ico              # Application icon
├── src/
│   ├── app.py                # Application orchestrator
│   ├── tray.py               # System tray management
│   ├── tracker.py            # Playlist tracking
│   ├── playlist.py           # Playlist data persistence
│   ├── i18n.py               # Internationalization
│   ├── locales/              # Translation files (one JSON per language)
│   └── platform_support/     # Platform-specific implementations
│       ├── base.py           # Abstract interface
│       ├── windows.py        # Windows implementation
│       ├── linux.py          # Linux implementation (stub)
│       └── macos.py          # macOS implementation (stub)
├── requirements.txt
└── .gitignore
```

## License

MIT
