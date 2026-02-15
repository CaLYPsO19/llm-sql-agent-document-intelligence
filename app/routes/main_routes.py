from flask import Blueprint, jsonify, request
from app.controllers.user_controller import register_user_controller, get_users_controller
from app.extensions import db
from sqlalchemy import text
import requests
import uuid
from app.controllers.pan_controller import verify_pan, verify_document

# from streamlit_ui import get_response

main_bp = Blueprint('main', __name__)

@main_bp.get('/')
def home():
    return jsonify({'status': 'ok', 'message': 'Welcome to Flask app'})

main_bp.post('/api/users')(register_user_controller)
main_bp.get('/api/users')(get_users_controller)

@main_bp.get("/test")
def test_api():
    return {"message": "API is working!"}, 200

# @main_bp.route("/users", methods=["GET"])
# def get_users():
#     try:
#         result = db.session.execute(
#             text("""$()""")
#         )

#         rows = result.fetchall()
#         users = [dict(row._mapping) for row in rows]

#         return jsonify({
#             "status": "success",
#             "count": len(users),
#             "data": users
#         }), 200

#     except Exception as e:
#         return jsonify({
#             "status": "error",
#             "message": str(e)
#         }), 500

# @main_bp.route("/users", methods=["POST"])
# def get_users():
#     # data = requests.get_json()
#     data = request.get_json(force=True)
#     query = data.get("query")

#     result = db.session.execute(text(query))
#     rows = result.fetchall()

#     return jsonify({
#         "status": "success",
#         "data": [dict(r._mapping) for r in rows]
#     })

# from flask import Blueprint, request, jsonify
# from sqlalchemy import text
# from app.extensions import db

main_bp = Blueprint("main_bp", __name__)

@main_bp.route("/users", methods=["POST"])
def get_users():
    print("Request hit /users route")

    try:
        data = request.get_json(force=True)
        print("JSON Received:", data)

        query = data.get("query")
        print("Query received:", query)

        result = db.session.execute(text(query))
        print("SQL Executed")

        rows = result.fetchall()
        print("Rows fetched:", len(rows))

        users = [dict(row._mapping) for row in rows]

        return jsonify({
            "status": "success",
            "count": len(users),
            "data": users
        }), 200

    except Exception as e:
        print("ERROR:", str(e))

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# await db.query(
#   "INSERT INTO chat_memory (session_id, role, message) VALUES (?, 'user', ?)",
#   [sessionId, userMessage]
# );


# ----------------------------
@main_bp.route("/demo", methods=["GET"])
def get_user():
    try:
        contractor_name = "Ashish  Trivedi"

        result = db.session.execute(
            text("""
                SELECT * 
                FROM contractor_purchase_report_data 
                WHERE name_contractor = :name
            """),
            {"name": contractor_name}
        )

        rows = result.fetchall()
        users = [dict(row._mapping) for row in rows]

        return jsonify({
            "status": "success",
            "count": len(users),
            "data": users
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

# ----------------------------

@main_bp.route("/verify-document", methods=["POST"])
def verify_document_route():
    return verify_pan() 

# -----final api-------------------
# @main_bp.route("/verify-doc", methods=["POST"])
# def verfiy_document():
#     return verify_document()