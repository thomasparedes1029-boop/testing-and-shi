function sendToServer() {
  const message = document.getElementById("inputText").value;

  fetch("/analyze", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ message })
  })
  .then(res => res.json())
  .then(data => {
    const resultBox = document.getElementById("resultBox");
    resultBox.innerHTML = `
      <h3>Analysis Result</h3>
      <p><strong>Input:</strong> ${data.input}</p>
      <p><strong>Detected Label:</strong> ${data.label}</p>
      <p><strong>Confidence:</strong> ${data.score}%</p>
    `;
  });
}
