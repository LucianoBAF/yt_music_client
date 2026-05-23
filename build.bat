@echo off
REM Build the standalone YTMusicClient.exe
echo Building executable...
pyinstaller yt_music_client.spec --noconfirm
echo.
echo Done! Output: dist\YTMusicClient.exe
