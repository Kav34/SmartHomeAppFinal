import json
from pathlib import Path
from flask import Flask, Blueprint, jsonify, Response, render_template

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
    return jsonify()

@app.route('/api/automations/<automation_id>', methods=['DELETE'])
def delete_automation():
    return jsonify()

@app.route('/api/automations/<automation_id>/toggle', methods=['POST'])
def toggle_automation():
    return jsonify()