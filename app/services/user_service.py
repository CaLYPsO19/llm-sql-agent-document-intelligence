from app.repositories.user_repository import create_user_repo, list_users_repo

def create_user_service(data: dict):
    name = data.get('name')
    if not name:
        raise ValueError('name is required')
    if len(name) < 3:
        raise ValueError('name must be at least 3 characters')
    user = create_user_repo({'name': name})
    return {'id': user.id, 'name': user.name}

def list_users_service():
    users = list_users_repo()
    return [{'id': u.id, 'name': u.name} for u in users]