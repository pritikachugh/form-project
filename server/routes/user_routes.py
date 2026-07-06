from flask import Blueprint, request, jsonify
from datetime import datetime
from models import validate_user

user_bp = Blueprint("user_bp", __name__)

@user_bp.route("/api/users", methods=["POST"])
def create_user():
    from app import db

    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    errors = validate_user(data)
    if errors:
        return jsonify({"errors": errors}), 400

    data["createdAt"] = datetime.utcnow()
    result = db.users.insert_one(data)
    data["_id"] = str(result.inserted_id)

    return jsonify(data), 201