from app.extensions import db
from app.models.user import User

def create_user_repo(payload: dict) -> User:
    user = User(name=payload['name'])
    db.session.add(user)
    db.session.commit()
    return user

def list_users_repo():
    return User.query.all()