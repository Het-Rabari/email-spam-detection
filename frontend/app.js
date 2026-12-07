const form = document.getElementById("predict-form");
const textarea = document.getElementById("email-text");
const loadExampleBtn = document.getElementById("load-example");
const predictBtn = document.getElementById("predict-btn");
const loadingState = document.getElementById("loading-state");
const resultCard = document.getElementById("result-card");
const resultTag = document.getElementById("result-tag");
const confidenceValue = document.getElementById("confidence-value");
const hamBar = document.getElementById("ham-bar");
const spamBar = document.getElementById("spam-bar");
const hamValue = document.getElementById("ham-value");
const spamValue = document.getElementById("spam-value");
const spamSignalsList = document.getElementById("spam-signals");
const hamSignalsList = document.getElementById("ham-signals");
const errorBox = document.getElementById("error-box");
const serviceStatus = document.getElementById("service-status");
const modelStatus = document.getElementById("model-status");
let examples = [];

function toPercent(value) {
  return `${(value * 100).toFixed(2)}%`;
}
function setLoading(isLoading) {
  loadingState.classList.toggle("hidden", !isLoading);
  predictBtn.disabled = isLoading;
  predictBtn.style.opacity = isLoading ? "0.75" : "1";
}
function showError(message) {
  errorBox.textContent = message;
  errorBox.classList.remove("hidden");
}
function clearError() {
  errorBox.classList.add("hidden");
  errorBox.textContent = "";
}
function clearSignals() {
  spamSignalsList.innerHTML = "";
  hamSignalsList.innerHTML = "";
}
function renderSignals(listElement, signals, type) {
  listElement.innerHTML = "";
  if (!signals || !signals.length) {
    const empty = document.createElement("li");
    empty.className = `signal-chip ${type}`;
    empty.textContent = "No strong indicators";
    listElement.appendChild(empty);
    return;
  }
  signals.forEach((signal) => {
    const li = document.createElement("li");
    li.className = `signal-chip ${type}`;
    li.textContent = `${signal.term} (${(signal.score * 100).toFixed(1)})`;
    listElement.appendChild(li);
  });
}
function renderResult(data) {
  const isSpam = data.label.toLowerCase() === "spam";
  resultTag.textContent = isSpam ? "SPAM" : "HAM";
  resultTag.className = isSpam ? "tag-spam" : "tag-ham";
  confidenceValue.textContent = toPercent(data.confidence);
  const hamPct = data.probabilities.ham;
  const spamPct = data.probabilities.spam;
  hamValue.textContent = toPercent(hamPct);
  spamValue.textContent = toPercent(spamPct);
  hamBar.style.width = `${(hamPct * 100).toFixed(2)}%`;
  spamBar.style.width = `${(spamPct * 100).toFixed(2)}%`;
  renderSignals(spamSignalsList, data.spam_signals, "spam-chip");
  renderSignals(hamSignalsList, data.ham_signals, "ham-chip");
  resultCard.classList.remove("hidden");
}
async function loadHealthStatus() {
  try {
    const response = await fetch("/api/health");
    if (!response.ok) throw new Error("Service unavailable");
    const payload = await response.json();
    serviceStatus.textContent = payload.status.toUpperCase();
    modelStatus.textContent = payload.model_ready ? "READY" : "NOT READY";
  } catch {
    serviceStatus.textContent = "OFFLINE";
    modelStatus.textContent = "UNKNOWN";
  }
}
async function loadExamples() {
  try {
    const response = await fetch("/api/examples");
    if (!response.ok) return;
    examples = await response.json();
  } catch {
    examples = [];
  }
}
loadExampleBtn.addEventListener("click", () => {
  if (!examples.length) {
    showError("No examples available yet. Please try again.");
    return;
  }
  clearError();
  const randomIndex = Math.floor(Math.random() * examples.length);
  textarea.value = examples[randomIndex];
  textarea.focus();
});
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  clearError();
  resultCard.classList.add("hidden");
  clearSignals();
  const text = textarea.value.trim();
  if (text.length < 5) {
    showError("Please enter at least 5 characters.");
    return;
  }
  setLoading(true);
  try {
    const response = await fetch("/api/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({text}),
    });
    const payload = await response.json();
    if (!response.ok) throw new Error(payload.detail || "Prediction failed.");
    renderResult(payload);
  } catch (error) {
    showError(error.message || "Something went wrong while calling the API.");
  } finally {
    setLoading(false);
  }
});
(async function init() {
  await Promise.all([loadHealthStatus(), loadExamples()]);
})();
