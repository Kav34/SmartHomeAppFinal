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


document.getElementById('captureImage').addEventListener('click', () => {
    alert('Image Captured - Havent added yet. ');
});


document.getElementById('stopStream').addEventListener('click', () => {
    if (confirm('Stop the camera stream?')) {
        // NEED TO FINISH
        alert('Stop Camera Stream - Havent added yet.');
    }
});