from app.extensions import db
from sqlalchemy import text
from sqlalchemy.orm import declarative_base
Base = declarative_base()

from app.models.user import User
# from app.models.chat_history import ChatHistory
# Base.metadata.create_all(bind=db.engine)


def create_tables():
    try:
        with db.engine.connect() as connection:
            connection.execute(text("""
            CREATE TABLE IF NOT EXISTS users_ai_poc (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(255) UNIQUE NOT NULL,
                age INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """))

            connection.execute(text("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INT AUTO_INCREMENT PRIMARY KEY,
                session_id VARCHAR(255) NOT NULL,
                role ENUM('user', 'assistant') NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """))

            connection.commit()
            print("Tables are created or already exist")

    except Exception as e:
        print("Error creating table:", e)

