import json, time, asyncio, threading
from pathlib import Path
from flask import Flask, Blueprint, jsonify, Response, render_template, request
from services.devices.smart_plug import get_plug
from services.devices.temp_sensor import DHT_SENSOR
import RPi.GPIO as GPIO

#automation_bp = Blueprint('automation', __name__)
#app = Flask(__name__) # REMOVE once tested routes


AUTOMATIONS_FILE = Path('automations.json')

# loads automations from json
def load_automations():
    if AUTOMATIONS_FILE.exists():
        return json.loads(AUTOMATIONS_FILE.read_text())
    return []

# saves automations to json file
def save_automations(automations):
    AUTOMATIONS_FILE.write_text(json.dumps(automations, indent=2))
    

# temp routes until works -> then isolate routes

# -----  ROUTES ----- 

#@app.route('/api/automations', methods=['GET'])
#def get_automations():
#    return jsonify(load_automations())

#@app.route('/api/automations', methods=['POST'])
def create_automations(data):
    data = request.get_json()
    automations = load_automations()
    automation = {
        'id' : str(time.time()),
        'enabled' : True,
        'when' : data['when'],
        'has' : data['has'],
        'then' : data['then'],
        'label' : data.get('label', '')
    }
    automations.append(automation)
    save_automations(automations)
    return automation

#@app.route('/api/automations/<automation_id>', methods=['DELETE'])
def delete_automation(automation_id):
    automations = [a for a in load_automations() if a['id'] != automation_id]
    save_automations(automations)
#    return jsonify({'success' : True})

#@app.route('/api/automations/<automation_id>/toggle', methods=['POST'])
def toggle_automation(automation_id):
    automations = load_automations()
    for a in automations:
        if a['id'] == automation_id:
            a['enabled'] = not a['enabled']
    save_automations(automations)
#    return jsonify({'success' : True})

def run_automations():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(21, GPIO.IN)
    
    while True:
        try:
            automations = load_automations()
            for auto in automations:
                if not auto.get('enabled'):
                    continue

                triggered = False

                if auto['when'] == 'temp':
                    temp = DHT_SENSOR.temperature
                    op, val = auto['has'][0], float(auto['has'][1:])
                    if op == '>' and temp > val:
                        triggered = True
                    elif op == '<' and temp < val:
                        triggered = True

                elif auto['when'] == 'motion':
                    triggered = GPIO.input(21) == GPIO.HIGH

                if triggered:
                    async def fire():
                        dev = await get_plug()
                        if auto['then'] == 'plug_on':
                            await dev.turn_on()
                        elif auto['then'] == 'plug_off':
                            await dev.turn_off()
                    asyncio.run(fire())

        except Exception as e:
            print(f"Automation engine error: {e}")

        time.sleep(10) 

# runs into an error - check later
def start_automation_engine():
    automation_thread = threading.Thread(target=run_automations, daemon=True)
    automation_thread.start()
