from flask import Flask
from app.extensions import db
from app.utils.db_health import check_db
from app.common import ask_sql as ask_sql
from app.routes.main_routes import main_bp
from app.utils.db_setup import create_tables
from config.development import DevelopmentConfig
from app.common import extract_sql as extract_sql
from app.errors.handlers import register_error_handlers
# from app.common import add_limit_clause as add_limit_clause
# from app.routes.main_routes import register_routes
import app.agents

def create_app(config_class=None):
    app = Flask(__name__, instance_relative_config=True)

    app.config.from_object(config_class)

    db.init_app(app)

    app.register_blueprint(main_bp)
    
    register_error_handlers(app)  

    with app.app_context():
        check_db()  
        create_tables() 
        # extract_sql()
        # add_limit_clause() 
        # ask_sql(text)
    return app



      





