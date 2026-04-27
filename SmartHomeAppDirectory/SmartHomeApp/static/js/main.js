// updates time
function updateTimestamp() {
    const now = new Date();
    const timestamp = now.toLocaleTimeString('en-GB', { hour12: false });
    document.getElementById('timestamp').textContent = timestamp;
}

setInterval(updateTimestamp, 1000);
updateTimestamp();

let tempChart = null;
let currentMins = 1;

function formatTimestamp(ts) {
    const d = new Date(ts * 1000);
    return d.toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
}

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

// Info Prompts for the user
document.getElementById('help').addEventListener('click', () => {
    alert('Welcome to E-Home. This platform offers a live camera feed, Temperature Sensor Monitor, Plug Control and Custom Automation Rules');
});

document.getElementById('plugHelp').addEventListener('click', () => {
        alert('To add a plug, you will need to first download the Tapo app and set up your plug. Once setup visit the settings in E-Home and enter the email, password and the plugs IP. This can be found in the Tapo app -> Plug -> Device Info');
});

// Fixed Plug not connecting - changed toggle from local to global due to closing stop stream.

// Control the Tapo Plug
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
    const plugCard = document.getElementById('plugCard');
    const status   = document.getElementById('plugStatus');
    const btn      = document.getElementById('toggleBtn');

    status.innerHTML = on
        ? '<span style="color:#6fcf97;font-weight:bold">ON</span>'
        : '<span style="color:#eb5757;font-weight:bold">OFF</span>';
    btn.textContent = on ? 'Turn Off' : 'Turn On';
    btn.className   = on ? 'turn-off' : 'turn-on';
    btn.disabled    = false;

    // Highlight border when on
    if (plugCard) {
        plugCard.style.borderColor = on ? 'var(--primary-color)' : 'var(--border-color)';
    }
}

async function updateDHT() {
    try {
        const res = await fetch('/api/sensor/dht');
        const data = await res.json();

        if (data.error) {
            document.getElementById('dhtTemp').textContent = 'Error';
            document.getElementById('dhtHumidity').textContent = 'Error';
            return;
        }

        document.getElementById('dhtTemp').textContent = `${data.temperature}°${data.unit}`;
        document.getElementById('dhtHumidity').textContent = `${data.humidity}%`;
        document.getElementById('dhtUpdated').textContent = new Date().toLocaleTimeString();
    } catch (err) {
        console.error('DHT fetch failed:', err);
    }
}

async function loadGraph(mins = 1) {
    currentMins = mins;

    ['15'].forEach(h => {
        const btn = document.getElementById(`btn${h}h`);
    });

   try {
        const res = await fetch(`/api/sensor/history?mins=${mins}`);
        const data = await res.json();

        if (data.length === 0) {
            console.log('NOOOO TEMPPPP HISTORYYYY!!!!');
            return;
        }

        const labels = data.map(d => formatTimestamp(d.timestamp));
        const temps = data.map(d => d.temp);
        const context = document.getElementById('tempChart').getContext('2d');

        if (tempChart) {
            tempChart.data.labels = labels;
            tempChart.data.datasets[0].data = temps;
            tempChart.update();
        } else {
            tempChart = new Chart(context, {
                type: 'line',
                data: {
                    labels,
                    datasets: [{
                        data: temps,
                        borderColor: '#3b82f6',
                        backgroundColor: 'rgba(59, 130, 246, 0.1)',
                        borderWidth: 1,
                        pointRadius: data.length > 50 ? 0 : 3,
                        pointHoverRadius: 4,
                        fill: true,
                        tension: 0.4 
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: {display:false},
                        tooltip: {
                            backgroundColor: '#1e293b',
                            borderColor: '#334155',
                            borderWidth: 1,
                            titleColor: '#cbd5e1',
                            bodyColor: '#f8fafc',
                            callbacks: {
                                label: context => `Temperature: ${context. parsed.y}C`
                            }
                        }
                    },
                    scales: {
                        x: {
                            grid: {color: '#334155'},
                            ticks: {
                                color: '#cbd5e1',
                                maxTicksLimit: 8,
                                font: {size: 11} }
                        },
                        y: {
                            grid: {color: '#334155'},
                            ticks: {
                                color: '#3b82f6',
                                font: {size: 11},
                                callback: val => `${val}C`
                             }                            
                        }
                    }
                }
            }); 
        }
        document.getElementById('graphLastUpdated').textContent= `Updated: ${new Date().toLocaleTimeString()}`;

         
   } catch (e) {
    console.error('GRAPH HAS FAILEDDDDDD', e);
   }

  
}

loadGraph(15);
setInterval(() => loadGraph(currentMins), 15000); //updates the graph every 15 secondss
updateDHT();
setInterval(updateDHT, 5000); // updates ever 5 seconds

fetchStatus();