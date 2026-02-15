from flask import request, jsonify
from app.services.user_service import create_user_service, list_users_service

def register_user_controller():
    data = request.get_json() or {}
    try:
        user = create_user_service(data)
        return jsonify({'message': 'User created', 'user': user}), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

def get_users_controller():
    users = list_users_service()
    return jsonify({'users': users}), 200