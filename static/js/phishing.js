document.addEventListener("DOMContentLoaded", () => {
  const quiz = document.getElementById("phishing-quiz");
  if (quiz) {
    const examples = JSON.parse(quiz.dataset.examples);
    let index = 0;
    let score = 0;
    const sender = document.getElementById("message-sender");
    const subject = document.getElementById("message-subject");
    const body = document.getElementById("message-body");
    const feedback = document.getElementById("feedback");
    const render = () => {
      const item = examples[index];
      sender.textContent = item.sender;
      subject.textContent = item.subject;
      body.textContent = item.message + (item.url ? "\nLink: " + item.url : "");
      document.getElementById("q-number").textContent = index + 1;
      document.getElementById("score").textContent = score;
      feedback.classList.add("hidden");
      document.querySelectorAll("[data-answer]").forEach((button) => button.disabled = false);
    };
    quiz.querySelectorAll("[data-answer]").forEach((button) => {
      button.addEventListener("click", () => {
        const chosenSafe = button.dataset.answer === "safe";
        const item = examples[index];
        const correct = chosenSafe === item.safe;
        if (correct) score += 1;
        document.getElementById("feedback-title").textContent = correct ? "CORRECT" : "INCORRECT";
        document.getElementById("feedback-title").className = correct ? "correct" : "incorrect";
        document.getElementById("feedback-explanation").textContent = item.explanation;
        const flags = document.getElementById("red-flags");
        flags.innerHTML = "";
        item.red_flags.forEach((flag) => {
          const li = document.createElement("li");
          li.textContent = "RED FLAG: " + flag;
          flags.appendChild(li);
        });
        if (!item.red_flags.length) flags.innerHTML = "<li>No strong suspicious red flag in this example.</li>";
        document.getElementById("score").textContent = score;
        feedback.classList.remove("hidden");
        document.getElementById("next-question").textContent = index === examples.length - 1 ? "RESTART QUIZ" : "NEXT QUESTION";
        document.querySelectorAll("[data-answer]").forEach((choice) => choice.disabled = true);
      });
    });
    document.getElementById("next-question").addEventListener("click", () => {
      if (index === examples.length - 1) { index = 0; score = 0; } else { index += 1; }
      render();
    });
    render();
  }

  const form = document.getElementById("training-login-form");
  if (form) {
    form.addEventListener("click", (event) => {
      event.preventDefault();

      document.getElementById("training-warning").classList.remove("hidden");
    });
  }
});
