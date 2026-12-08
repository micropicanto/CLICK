document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".tab").forEach((tab) => {
    tab.addEventListener("click", () => {
      document.querySelectorAll(".tab, .tab-panel").forEach((item) => item.classList.remove("active"));
      tab.classList.add("active");
      document.getElementById(tab.dataset.tab).classList.add("active");
    });
  });

  const approve = document.getElementById("approve-request");
  if (approve) {
    approve.addEventListener("click", () => { const result = document.getElementById("payment-result"); result.innerHTML = "<strong>TRAINING SIMULATION</strong><p>Approving a payment request can authorize money to leave your account.</p>"; result.classList.remove("hidden"); });
  }
  const decline = document.getElementById("decline-request");
  if (decline) {
    decline.addEventListener("click", () => {
      const result = document.getElementById("payment-result");
      result.innerHTML = "<strong>DECLINE: GOOD ACTION</strong><p>Declining a payment request may prevent money from leaving your account.</p><h3>PAYMENT REQUEST ≠ MONEY RECEIVED</h3>";
      result.classList.remove("hidden");
    });
  }

  document.querySelectorAll("[data-pin-answer]").forEach((button) => {
    button.addEventListener("click", () => {
      const correct = button.dataset.pinAnswer === "scam";
      const result = document.getElementById("pin-result");
      result.innerHTML = correct
        ? "<strong>CORRECT: SCAM</strong><p>Your UPI PIN is used to authorize payments. Never share it.</p><h3>PIN = PAY</h3>"
        : "<strong>INCORRECT</strong><p>Asking for a UPI PIN is a scam. Never share it.</p><h3>PIN = PAY</h3>";
      result.classList.remove("hidden");
    });
  });

  const grid = document.getElementById("screenshot-grid");
  if (grid) {
    const examples = JSON.parse(grid.dataset.examples);
    examples.forEach((item) => {
      const card = document.createElement("button");
      card.className = "payment-example";
      card.innerHTML = `<strong>PAYMENT STATUS</strong><b>${item.status}</b><span>AMOUNT ${item.amount}</span><span>${item.timestamp}</span><small>REF ${item.reference || "NOT SHOWN"} · TRAINING DEMO</small>`;
      card.addEventListener("click", () => showForensic(item));
      grid.appendChild(card);
    });
  }

  function showForensic(item) {
    const result = document.getElementById("screenshot-result");
    result.innerHTML = `<h3>FAKE PAYMENT FORENSIC VIEW</h3><dl><dt>AMOUNT</dt><dd>${item.amount}</dd><dt>STATUS</dt><dd>${item.status}</dd><dt>TIMESTAMP</dt><dd>${item.timestamp}</dd><dt>REFERENCE ID</dt><dd>${item.reference || "NOT SHOWN"}</dd><dt>PAYMENT INFORMATION</dt><dd>${item.message}</dd></dl><button class="button primary" id="show-red-flags">SHOW RED FLAGS</button><ul id="forensic-flags"></ul><strong>SCREENSHOT ≠ PAYMENT</strong><p>Verify the transaction in your own bank/UPI application.</p>`;
    result.classList.remove("hidden");
    document.getElementById("show-red-flags").addEventListener("click", () => {
      const list = document.getElementById("forensic-flags");
      list.innerHTML = item.checks.map((check) => "<li>" + check + "</li>").join("");
    });
  }

  document.querySelectorAll("[data-release]").forEach((button) => {
    button.addEventListener("click", () => {
      const correct = button.dataset.release === "verify";
      const result = document.getElementById("screenshot-result");
      if (!correct) {
        result.innerHTML = "<strong>INCORRECT</strong><p>Never release goods based only on a screenshot. Verify the payment in your own account.</p><h3>SCREENSHOT ≠ PAYMENT</h3>";
      } else {
        result.innerHTML = "<strong>CORRECT</strong><p>Verify the transaction in your own bank/UPI application before releasing the product.</p><h3>SCREENSHOT ≠ PAYMENT</h3>";
      }
      result.classList.remove("hidden");
    });
  });
});
