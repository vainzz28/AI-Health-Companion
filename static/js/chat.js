
function appendChat(who, text) {
  const box = document.createElement('div');
  box.style.marginBottom='8px';
  if (who==='user') box.innerHTML = '<div style="color:var(--accent)">You:</div><div>'+text+'</div>';
  else box.innerHTML = '<div style="color:var(--accent-2)">Assistant:</div><div>'+text+'</div>';
  document.getElementById('chatbox').appendChild(box);
  document.getElementById('chatbox').scrollTop = document.getElementById('chatbox').scrollHeight;
}
async function sendMessage() {
  const inp = document.getElementById('msg');
  const text = inp.value.trim();
  if (!text) return;
  appendChat('user', text);
  inp.value='';
  try {
    const resp = await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({message:text})});
    const data = await resp.json();
    appendChat('bot', data.reply);
    if ('speechSynthesis' in window) {
      const utter = new SpeechSynthesisUtterance(data.reply);
      utter.lang = 'en-US';
      window.speechSynthesis.speak(utter);
    }
  } catch (e) {
    appendChat('bot', 'Error: backend not reachable.');
  }
}
function startListening() {
  if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
    alert('Speech recognition not supported in this browser.');
    return;
  }
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  const recognition = new SpeechRecognition();
  recognition.lang = 'en-US';
  recognition.interimResults = false;
  recognition.maxAlternatives = 1;
  recognition.onresult = function(event) {
    const text = event.results[0][0].transcript;
    document.getElementById('msg').value = text;
    sendMessage();
  };
  recognition.onerror = function(e){ alert('Speech recognition error: '+ e.error); }
  recognition.start();
}
