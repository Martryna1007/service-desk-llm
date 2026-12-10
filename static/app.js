const form = document.querySelector("form");
const ticket = document.querySelector("#ticket");
const empty = document.querySelector("#empty");
const statusLine = document.querySelector("#status");
const category = document.querySelector("#category");
const steps = document.querySelector("#steps");
const submit = form.querySelector("button");

document.querySelectorAll("[data-example]").forEach((button) => {
  button.addEventListener("click", () => {
    ticket.value = button.dataset.example;
    ticket.focus();
  });
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  submit.disabled = true;
  empty.hidden = true;
  statusLine.textContent = "Model analizuje zgłoszenie…";
  category.textContent = "";
  steps.replaceChildren();
  try {
    const response = await fetch("/api/triage", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ticket: ticket.value})
    });
    const data = await response.json();
    if (!response.ok || data.status === "review") {
      statusLine.textContent = data.error || data.message;
      return;
    }
    statusLine.textContent = data.source.title;
    category.textContent = data.category + " · Źródło: " + data.source.id;
    for (const step of data.source.steps) {
      const row = document.createElement("li");
      row.textContent = step;
      steps.append(row);
    }
  } catch {
    statusLine.textContent = "Nie udało się połączyć z aplikacją.";
  } finally {
    submit.disabled = false;
  }
});


