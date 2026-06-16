const container = document.getElementById('plcs');
const source = new EventSource('/stream');

source.onmessage = function(e) {
  const states = JSON.parse(e.data);
  container.innerHTML = '';
  states.forEach(s => {
    const el = document.createElement('div');
    el.className = 'plc';
    el.innerHTML = `<div class="id">${s.id}</div><div>Value: <b>${s.value}</b></div><div>State: ${s.status}</div>`;
    container.appendChild(el);
  });
};

source.onerror = function(e) {
  console.error('EventSource failed:', e);
};
