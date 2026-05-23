const { app, BrowserWindow, globalShortcut, shell, session } = require("electron");
const path = require("path");

const YTM_URL = "https://music.youtube.com";

let mainWindow;

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 1280,
    height: 800,
    minWidth: 800,
    minHeight: 600,
    title: "YT Music Client",
    autoHideMenuBar: true,
    backgroundColor: "#030303",
    webPreferences: {
      preload: path.join(__dirname, "preload.js"),
      // Allow the YT Music web app to function properly
      contextIsolation: true,
      nodeIntegration: false,
    },
  });

  // Set a proper user agent so YT Music doesn't block or serve a mobile version
  const userAgent = mainWindow.webContents.getUserAgent().replace(/Electron\/\S+\s/, "");
  mainWindow.webContents.setUserAgent(userAgent);

  // Load YT Music
  mainWindow.loadURL(YTM_URL);

  // Open external links in the default browser instead of in-app
  mainWindow.webContents.setWindowOpenHandler(({ url }) => {
    if (!url.startsWith("https://music.youtube.com")) {
      shell.openExternal(url);
      return { action: "deny" };
    }
    return { action: "allow" };
  });

  // Navigate within the app for internal links
  mainWindow.webContents.on("will-navigate", (event, url) => {
    // Allow Google sign-in flow
    if (
      url.startsWith("https://accounts.google.com") ||
      url.startsWith("https://music.youtube.com")
    ) {
      return;
    }
    event.preventDefault();
    shell.openExternal(url);
  });

  // Update window title based on the currently playing song
  mainWindow.webContents.on("page-title-updated", (event, title) => {
    mainWindow.setTitle(title || "YT Music Client");
  });

  mainWindow.on("closed", () => {
    mainWindow = null;
  });
}

// Allow only one instance of the app
const gotTheLock = app.requestSingleInstanceLock();
if (!gotTheLock) {
  app.quit();
} else {
  app.on("second-instance", () => {
    if (mainWindow) {
      if (mainWindow.isMinimized()) mainWindow.restore();
      mainWindow.focus();
    }
  });

  app.whenReady().then(() => {
    createWindow();

    // Register media key shortcuts for play/pause, next, previous
    try {
      globalShortcut.register("MediaPlayPause", () => {
        mainWindow?.webContents.executeJavaScript(
          `document.querySelector('.play-pause-button button, [aria-label="Play"], [aria-label="Pause"]')?.click()`
        );
      });
      globalShortcut.register("MediaNextTrack", () => {
        mainWindow?.webContents.executeJavaScript(
          `document.querySelector('.next-button button, [aria-label="Next"]')?.click()`
        );
      });
      globalShortcut.register("MediaPreviousTrack", () => {
        mainWindow?.webContents.executeJavaScript(
          `document.querySelector('.previous-button button, [aria-label="Previous"]')?.click()`
        );
      });
    } catch (e) {
      console.log("Could not register media keys:", e.message);
    }

    app.on("activate", () => {
      if (BrowserWindow.getAllWindows().length === 0) createWindow();
    });
  });

  app.on("window-all-closed", () => {
    globalShortcut.unregisterAll();
    app.quit();
  });
}
