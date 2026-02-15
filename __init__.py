# Py module(can be imported anywhere)
from flask import Flask

def create_app():
    app = Flask(__name__)
    app.secret_key = 'secret-key'
    app.register_blueprint(main_bp)
    return app