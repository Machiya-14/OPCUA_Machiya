const container = document.getElementById('plcs');
const connectionStatus = document.getElementById('connection-status');
const plcCount = document.getElementById('plc-count');
const lastUpdate = document.getElementById('last-update');
const source = new EventSource('/stream');

function updateTime() {
  const now = new Date();
  lastUpdate.textContent = now.toLocaleTimeString('en-US');
}

source.onmessage = function(e) {
  const states = JSON.parse(e.data);
  container.innerHTML = '';
  plcCount.textContent = states.length;
  connectionStatus.textContent = 'Connected';
  updateTime();
  
  states.forEach(s => {
    const el = document.createElement('div');
    el.className = 'plc-card';
    el.innerHTML = `
      <div class="plc-id">${s.id}</div>
      <div class="plc-info">
        <span>Parameter:</span>
        <span>Value</span>
      </div>
      <div class="plc-value">${s.value}%</div>
      <div class="plc-info">
        <span>Status:</span>
        <span>${s.status}</span>
      </div>
      <div class="plc-status">● Online</div>
    `;
    container.appendChild(el);
  });
};

source.onerror = function(e) {
  console.error('EventSource failed:', e);
  connectionStatus.textContent = 'Disconnected';
};
