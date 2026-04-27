#BLUEPRINT FOLDER FOR AUTOMATION ROUTES
from flask import Blueprint, jsonify, request
from services.automations import load_automations, create_automations, delete_automation, toggle_automation, latest_event
from services.config import load_config, save_config

automations_bp = Blueprint('automations', __name__)

@automations_bp.route('/api/automations', methods=['GET'])
def get_automations():
    return jsonify(load_automations())

@automations_bp.route('/api/automations', methods=['POST'])
def create_automation_route():
    data = request.get_json()
    automation = create_automations(data)
    return jsonify(automation), 201

@automations_bp.route('/api/automations/<automation_id>', methods=['DELETE'])
def delete_automation_route(automation_id):
    delete_automation(automation_id)
    return jsonify({'success': True})

@automations_bp.route('/api/automations/<automation_id>/toggle', methods=['POST'])
def toggle_automation_route(automation_id):
    toggle_automation(automation_id)
    return jsonify({'success': True})

@automations_bp.route('/api/events/latest')
def get_latest_event():
    return jsonify(latest_event)

@automations_bp.route('/api/config', methods=['GET'])
def get_config():
    config = load_config()
    config.pop('tapo_password', None)
    return jsonify(config)

@automations_bp.route('/api/config', methods=['POST'])
def update_config():
    save_config(request.get_json())
    return jsonify({'success': True})

