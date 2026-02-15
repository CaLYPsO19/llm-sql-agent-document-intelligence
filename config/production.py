class ProductionConfig:
    DEBUG = False
    SECRET_KEY = 'abc'
    SQLALCHEMY_DATABASE_URI = 'postgresql://user:pass@host/dbname'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_ERRORS = False
