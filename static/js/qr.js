document.addEventListener("DOMContentLoaded", () => {
  const replace = document.getElementById("replace-qr");
  if (replace) {
    replace.addEventListener("click", () => {
      document.getElementById("fake-sticker").classList.remove("hidden");
      document.getElementById("qr-feedback").classList.remove("hidden");
    });
  }
});
