import json
from pathlib import Path
from flask import Flask, Blueprint, jsonify, Response, render_template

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

# ROUTES

@app.route('/api/automations', methods=['GET'])
def get_automations():
    return jsonify(load_automations())

@app.route('/api/automations', methods=['POST'])
def create_automations():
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
    return jsonify(automation), 201

@app.route('/api/automations/<automation_id>', methods=['DELETE'])
def delete_automation(automation_id):
    automations = [a for a in load_automations() if a['id'] != automation_id]
    save_automations(automations)
    return jsonify({'success' : True})

@app.route('/api/automations/<automation_id>/toggle', methods=['POST'])
def toggle_automation(automation_id):
    automations = load_automations()
    for a in automations:
        if a['id'] == automation_id:
            a['enabled'] = not a['enabled']
    save_automations(automations)
    return jsonify({'success' : True})
