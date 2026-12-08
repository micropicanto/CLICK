document.addEventListener("DOMContentLoaded", () => {
  const replace = document.getElementById("replace-qr");
  if (replace) {
    replace.addEventListener("click", () => {
      const hidden = document.getElementById("fake-sticker").classList.toggle("hidden");
      document.getElementById("qr-feedback").classList.toggle("hidden", hidden);
      replace.textContent = hidden ? "SIMULATE QR STICKER REPLACEMENT" : "RESET DEMONSTRATION";
    });
  }
});
