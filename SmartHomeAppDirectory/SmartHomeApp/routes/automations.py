from flask import Blueprint, jsonify, request
from services.automations import load_automations, create_automations, delete_automation, toggle_automation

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