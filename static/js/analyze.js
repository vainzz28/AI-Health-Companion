
async function analyzeImage(fileInputId, resultContainerId) {
  const input = document.getElementById(fileInputId);
  const file = input.files[0];
  if (!file) { alert('Please choose an image'); return; }
  const form = new FormData();
  form.append('image', file);
  const resDiv = document.getElementById(resultContainerId);
  resDiv.innerHTML = '<div class="small-muted">Uploading and analyzing... <span style="color:var(--accent)">please wait</span></div><div class="progress"><i></i></div>';
  try {
    const resp = await fetch('/analyze', { method: 'POST', body: form });
    const data = await resp.json();
    resDiv.innerHTML = `<div class="result"><strong>Prediction:</strong> ${data.prediction} <br/> <strong>Confidence:</strong> ${Math.round(data.confidence*100)}%</div>`;
  } catch (e) {
    resDiv.innerHTML = '<div class="result">Analysis failed. Is the backend running? See README.</div>';
  }
}
