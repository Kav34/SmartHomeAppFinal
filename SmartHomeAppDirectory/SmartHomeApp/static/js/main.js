// updates time
function updateTimestamp() {
    const now = new Date();
    const timestamp = now.toLocaleTimeString('en-GB', { hour12: false });
    document.getElementById('timestamp').textContent = timestamp;
}

setInterval(updateTimestamp, 1000);
updateTimestamp();

// camera status
async function loadCameraStatus() {
    try {
        const response = await fetch('/api/camera/status');
        const data = await response.json();
        
        document.getElementById('cameraStatus').textContent = 
            data.status.charAt(0).toUpperCase() + data.status.slice(1);
        document.getElementById('resolution').textContent = data.resolution;
        document.getElementById('fps').textContent = data.fps;
        document.getElementById('interface').textContent = data.interface;
    } catch (error) {
        console.error('Error loading camera status:', error);
    }
}

loadCameraStatus();

/*
// kasa plug toggle
document.querySelectorAll('.socket-card').forEach(card => {
    const toggle = card.querySelector('input[type="checkbox"]');
    const status = card.querySelector('.socket-status');
    const socketId = card.dataset.socket;
    
    toggle.addEventListener('change', async () => {
        try {
            const response = await fetch(`/api/kasa/${socketId}/toggle`, {
                method: 'POST'
            });
            const data = await response.json();
            
            status.textContent = data.state ? 'On' : 'Off';
            card.style.borderColor = data.state ? 'var(--primary-color)' : 'var(--border-color)';
        } catch (error) {
            console.error('Error toggling socket:', error);
            toggle.checked = !toggle.checked;
        }
    });
});

*/
document.getElementById('captureImage').addEventListener('click', () => {
    alert('Image Captured - Havent added yet. ');
});


document.getElementById('stopStream').addEventListener('click', () => {
    if (confirm('Stop the camera stream?')) {
        // NEED TO FINISH
        alert('Stop Camera Stream - Havent added yet.');
    }


    let isOn = false;

    async function fetchStatus() {
      try {
        const res = await fetch('/status');
        const data = await res.json();
        updateUI(data.is_on);
      } catch (e) {
        document.getElementById('error').textContent = 'Could not reach plug.';
      }
    }

    async function toggle() {
      const btn = document.getElementById('toggleBtn');
      btn.disabled = true;
      document.getElementById('error').textContent = '';
      try {
        const endpoint = isOn ? '/off' : '/on';
        const res = await fetch(endpoint, { method: 'POST' });
        const data = await res.json();
        updateUI(data.is_on);
      } catch (e) {
        document.getElementById('error').textContent = 'Action failed. Try again.';
      }
      btn.disabled = false;
    }

    function updateUI(on) {
      isOn = on;
      const icon   = document.getElementById('icon');
      const status = document.getElementById('statusText');
      const btn    = document.getElementById('toggleBtn');

      icon.className   = 'plug-icon ' + (on ? 'on' : 'off');
      status.innerHTML = on
        ? '<span class="on">ON</span>'
        : '<span class="off">OFF</span>';
      btn.textContent  = on ? 'Turn Off' : 'Turn On';
      btn.className    = on ? 'turn-off' : 'turn-on';
      btn.disabled     = false;
    }

    fetchStatus();

    /*
});



// Scan for plugs on the network
document.getElementById('scanBtn').addEventListener('click', async () => {
    const btn = document.getElementById('scanBtn');
    const grid = document.getElementById('socketsGrid');
    
    btn.textContent = 'Scanning...';
    btn.disabled = true;

    const res = await fetch('/api/kasa/scan', { method: 'POST' });
    const data = await res.json();

    btn.textContent = 'Scan for Plugs';
    btn.disabled = false;

    if (data.devices.length === 0) {
        grid.innerHTML = '<p>No plugs found. Check WiFi connection.</p>';
        return;
    }

    // card for each plug
    grid.innerHTML = '';
    data.devices.forEach(device => {
        const card = document.createElement('div');
        card.className = 'socket-card';
        card.innerHTML = `
            <h4>${device.alias}</h4>
            <p class="socket-status">${device.is_on ? 'On' : 'Off'}</p>
            <p class="socket-kasa">${device.ip_address}</p>
            <label class="toggle">
                <input type="checkbox" ${device.is_on ? 'checked' : ''}>
                <span class="toggle-slider"></span>
            </label>
        `;

        
        const checkbox = card.querySelector('input[type="checkbox"]');
        const status = card.querySelector('.socket-status');

        checkbox.addEventListener('change', async () => {
            checkbox.disabled = true; // prevent double clicks

            const res = await fetch(`/api/kasa/${device.ip_address}/toggle`, {
                method: 'POST'
            });
            const result = await res.json();

            checkbox.checked = result.is_on;
            status.textContent = result.is_on ? 'On' : 'Off';
            checkbox.disabled = false;
        });

        grid.appendChild(card);
    });

    */
});