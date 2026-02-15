# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy

# db = SQLAlchemy()

# def create_app():
#     app = Flask(__name__)

#     app.config['SECRET_KEY'] = 'secret-key'
#     app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
#     app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#     db.init_app(app)

#     from app .utils.routes import main_bp
#     app.register_blueprint(main_bp)

#     return app

# +++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# to remove
from flask_sqlalchemy import SQLAlchemy
from flask import Flask
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

def init_db():
    try:
        with app.app_context():
            db.engine.connect()
            print("MySQL connection has been established successfully.")
    except Exception as e:
        print("Unable to connect to the database:", type(e).__name__, "-", e)




