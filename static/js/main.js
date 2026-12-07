document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    document.querySelectorAll(".feedback").forEach((item) => item.classList.add("hidden"));
  }
});

const timer = document.getElementById("timer");
const startPractice = document.getElementById("start-practice");
if (timer && startPractice) {
  startPractice.addEventListener("click", () => {
    let seconds = 60;
    timer.textContent = "01:00";
    startPractice.disabled = true;
    const interval = window.setInterval(() => {
      seconds -= 1;
      timer.textContent = "00:" + String(seconds).padStart(2, "0");
      if (seconds <= 0) {
        window.clearInterval(interval);
        document.getElementById("time-result").classList.remove("hidden");
        timer.textContent = "00:00";
      }
    }, 1000);
  });
}
