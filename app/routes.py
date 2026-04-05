from flask import Blueprint, jsonify, request
from app import db
from app.models import User

main = Blueprint("main", __name__)

@main.route("/")
def index():
    return jsonify({"status": "ok", "message": "Flask + MySQL on GCP"})

@main.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])

@main.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    user = User(name=data["name"], email=data["email"])
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201