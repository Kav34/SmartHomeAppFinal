import cv2, asyncio, os, time, adafruit_dht, board, json
from flask import Flask, jsonify, render_template, Response, request
from kasa import Discover
from dotenv import load_dotenv
import threading
from io import BytesIO
from pathlib import Path
from routes.devices import devices_bp
from routes.automations import automations_bp
from services.devices.camera import release
from services.automations import start_automation_engine

#load_dotenv()

# creates webpage
app = Flask(__name__, template_folder='pages')
print("MAIN -------------start_automation_engine()xxxxxxxxxxxxxxxxxxxxxxx")
start_automation_engine()

app.register_blueprint(devices_bp)
app.register_blueprint(automations_bp)

"""
# USB camera
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)


time.sleep(2)

# if camera is running ?
camera_active = True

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
        
 """
        
# default route to index page / dashboard (temp until login page complete)
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/automation')
def automation():
    return render_template('automation.html')

@app.route('/settings')
def settings():
    return render_template('settings.html')

"""

# routes the camera feed to my frontend dashboard
@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

# 
@app.route('/api/camera/status')
def camera_status():
    return jsonify({
        'status': 'active' if camera_active else 'inactive',
        'resolution': '1280x720',
        'fps': 30,
        'interface': 'USB'
    })


USERNAME = os.getenv("TAPO_USERNAME")
PASSWORD = os.getenv("TAPO_PASSWORD")
PLUG_IP = os.getenv("PLUG_IP")

async def get_plug():
    #connects to the plug - returns the plugs
    dev = await Discover.discover_single(PLUG_IP, username=USERNAME, password=PASSWORD)
    await dev.update()
    return dev

@app.route("/status")
def status():
    async def _status():
        dev = await get_plug()
        return dev.is_on
    is_on = asyncio.run(_status())
    return jsonify({"is_on": is_on})

@app.route("/on", methods=["POST"])
def turn_on():
    async def _on():
        dev = await get_plug()
        await dev.turn_on()
    asyncio.run(_on())
    return jsonify({"success": True, "is_on": True})


@app.route("/off", methods=["POST"])
def turn_off():
    async def _off():
        dev = await get_plug()
        await dev.turn_off()
    asyncio.run(_off())
    return jsonify({"success": True, "is_on": False})


DHT_SENSOR = adafruit_dht.DHT11(board.D4) #DHT11 Sensor is connected to Pi

@app.route('/api/sensor/dht')
def dht_sensor():
    try:
        temperature = DHT_SENSOR.temperature
        humidity = DHT_SENSOR.humidity
        if humidity is not None and temperature is not None:
            return jsonify({
                'temperature' : round(temperature, 1),
                'humidity' : round(humidity, 1),
                'unit': 'C'
            })
        return jsonify({'error' : 'Sensor did not return'}), 500
    except RuntimeError as e:
        return jsonify({'error': str(e)}), 500
    
"""

if __name__ == '__main__':
    
    try:
        app.run(host='0.0.0.0', port=5000, threaded=True)
    finally:
        release()
        #cap.release()
        
        
"""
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
            discovered_devices[addr] = dev  # stores plug - FAIls to discover due to auth - connect by ip?
            found.append({
                'alias': dev.alias,
                'ip_address': addr,
                'is_on': dev.is_on
            })
        return found

    found = asyncio.run(_scan())
    return jsonify({'devices': found})

"""
     