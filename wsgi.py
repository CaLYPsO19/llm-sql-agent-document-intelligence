from app import create_app
from config.production import ProductionConfig
from config.development import DevelopmentConfig
# from app.middlewares.security_middleware import SecurityMiddleware

app = create_app(DevelopmentConfig)

# app.wsgi_app = SecurityMiddleware(app.wsgi_app)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)