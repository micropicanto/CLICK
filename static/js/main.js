document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    document.querySelectorAll(".feedback").forEach((item) => item.classList.add("hidden"));
  }
});

const fullscreenToggle = document.getElementById('fullscreen-toggle');
if (fullscreenToggle) {
  if (!document.fullscreenEnabled) fullscreenToggle.hidden = true;
  fullscreenToggle.addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch (error) { console.warn('Fullscreen unavailable', error); }
  });
  document.addEventListener('fullscreenchange', () => {
    fullscreenToggle.textContent = document.fullscreenElement ? 'Exit fullscreen' : 'Fullscreen';
  });
}
