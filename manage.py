# import click
# from app import create_app
# from config.development import DevelopmentConfig
# from app.extensions import db

# app = create_app(DevelopmentConfig)

# @click.group()
# def cli():
#     pass

# @cli.command('create-db')
# def create_db():
#     with app.app_context():
#         db.create_all()
# click.echo('DB created')

# if __name__ == '__main__':
#     cli()