from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

DB_URI = (
    f"{os.getenv('DB_dialect')}+pymysql://"
    f"{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB')}"
)

try:
    engine = create_engine(DB_URI, echo=True)

    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
        print("MySQL Database Connected Successfully")

except Exception as e:
    print("Database Connection Failed:", e)
