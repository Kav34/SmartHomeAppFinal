from flask import Flask, jsonify, request
from gpiozero import LED, motionSensor
import time

app = Flask(__name__)

light = LED(17) #control a light on GPIO pin 17

@app.route('/api/light/on', methods=['POST'])
def light_on():
    light.on()
    return jsonify({'status': 'Light turned ON'})

@app.route('/api/light/off', methods=['POST'])
def light_off():
    light.off()
    return jsonify({'status': 'Light turned OFF'})

