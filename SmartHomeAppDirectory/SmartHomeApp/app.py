from flask import Flask, render_template, Response, jsonify, request
from kasa import Discover, Device as KasaDevice
from dotenv import load_dotenv
import cv2, asyncio, os, time
import threading
from io import BytesIO

load_dotenv()

# creates webpage
app = Flask(__name__, template_folder='pages')

# USB camera
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)


time.sleep(2)

# if camera is running ?
camera_active = True

# stores plug in memory 
discovered_devices = {}

# captures frames from camera - formatting needed 


def generate_frames():
    while camera_active:
        ret, frame = cap.read()
        if not ret:
            continue

        ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
        if not ret:
            continue
   
        frame_bytes = buffer.tobytes()
        
        # pause function - should do one frame?
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/api/camera/status')
def camera_status():
    return jsonify({
        'status': 'active' if camera_active else 'inactive',
        'resolution': '1280x720',
        'fps': 30,
        'interface': 'USB'
    })

# NOT FINISHED.

@app.route('/api/kasa/scan', methods=['POST'])
def scan():
    async def _scan():
        devices = await Discover.discover(
            username=os.getenv("TPLINK_USERNAME"),
            password=os.getenv("TPLINK_PASSWORD")
        )
        found = []
        for addr, dev in devices.items():
            await dev.update()
            discovered_devices[addr] = dev  # stores by IP
            found.append({
                'alias': dev.alias,
                'ip_address': addr,
                'is_on': dev.is_on
            })
        return found

    found = asyncio.run(_scan())
    return jsonify({'devices': found})

@app.route('/api/kasa/<path:ip>/toggle', methods=['POST'])
def toggle(ip):
    #Toggle plug on/off by IP address
    async def _toggle():
        dev = await KasaDevice.connect(
            host=ip,
            username=os.getenv("TPLINK_USERNAME"),
            password=os.getenv("TPLINK_PASSWORD")
        )
        await dev.update()
        if dev.is_on:
            await dev.turn_off()
        else:
            await dev.turn_on()
        await dev.update()
        return dev.is_on

    new_state = asyncio.run(_toggle())
    return jsonify({'ip': ip, 'is_on': new_state})

if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', port=5000, threaded=True)
    finally:
        cap.release()