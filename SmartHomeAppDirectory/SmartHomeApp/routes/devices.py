"""ROUTE file for all devices - clearing app.py"""
from flask import Blueprint, jsonify, Response
from services.devices.camera import generate_frames, camera_status
from services.devices.smart_plug import status as plug_status, turn_on, turn_off
from services.devices.temp_sensor import get_dht_sensor

devices_bp = Blueprint('devices', __name__)

# CAMERA ROUTES
@devices_bp.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')
    
@devices_bp.route('/api/camera/status')
def get_camera_status():
    return jsonify(camera_status())

# TAPO PLUG

@devices_bp.route('/status')
def status():
    return jsonify({"is_on": plug_status()})

@devices_bp.route('/on', methods=['POST'])
def on():
    turn_on()
    return jsonify({"success": True, "is_on": True})

@devices_bp.route('/off', methods=['POST'])
def off():
    turn_off()
    return jsonify({"success": True, "is_on": False})

# TEMP SENSOR

@devices_bp.route('/api/sensor/dht')
def dht_sensor():
    data, status_code = get_dht_sensor()
    print(data)
    print(status_code)
    return jsonify(data), status_code