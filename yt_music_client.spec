# -*- mode: python ; coding: utf-8 -*-
import os

block_cipher = None

# Collect all locale JSON files
locales_dir = os.path.join('src', 'locales')
locale_files = [(os.path.join(locales_dir, f), os.path.join('src', 'locales'))
                for f in os.listdir(locales_dir) if f.endswith('.json')]

# Include the icon file for runtime access
icon_file = os.path.join('assets', 'icon.ico')
locale_files.append((icon_file, 'assets'))

a = Analysis(
    ['yt_music_client.py'],
    pathex=[],
    binaries=[],
    datas=locale_files,
    hiddenimports=[
        'pystray._win32',
        'clr',
        'webview',
        'webview.platforms.edgechromium',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='YTMusicClient',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    icon='assets/icon.ico',
)
