const output = document.getElementById("output");

document.getElementById("getHelp").addEventListener("click", async () => {
  const lawInput = document.getElementById("law-input").value;
  const district = document.getElementById("district-input").value || "திருநெல்வேலி";

  const res = await fetch("/get_law", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ law_input: lawInput, district: district })
  });

  const data = await res.json();
  output.textContent = data.reply;
  speakTamil(data.reply);
});

document.getElementById("voice").addEventListener("click", () => {
  const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  recognition.lang = 'ta-IN';
  recognition.start();
  recognition.onresult = (event) => {
    document.getElementById("law-input").value = event.results[0][0].transcript;
  };
});

function speakTamil(text) {
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = "ta-IN";
  utter.rate = 0.95;
  window.speechSynthesis.speak(utter);
}