from sqlalchemy import create_engine, text
from flask import current_app

def check_db():
    print("db_health.py is being loaded")
    uri = current_app.config["SQLALCHEMY_DATABASE_URI"]
    engine = create_engine(uri)

    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
        print("Database Connected")



