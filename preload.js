// Preload script — runs in a secure context before the page loads.
// Injects a small CSS tweak to hide the "Install YTMusicClient" PWA banner
// and make the app feel more native.

window.addEventListener("DOMContentLoaded", () => {
  const style = document.createElement("style");
  style.textContent = `
    /* Hide the "Get the app" / PWA install prompts */
    ytmusic-popup-container,
    tp-yt-paper-dialog.ytmusic-popup-container {
      display: none !important;
    }

    /* Remove the thin scrollbar for a cleaner look */
    ::-webkit-scrollbar {
      width: 8px;
    }
    ::-webkit-scrollbar-track {
      background: #030303;
    }
    ::-webkit-scrollbar-thumb {
      background: #555;
      border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: #888;
    }
  `;
  document.head.appendChild(style);
});
