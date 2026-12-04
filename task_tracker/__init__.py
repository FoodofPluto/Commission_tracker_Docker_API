from flask import Flask
from task_tracker import app_config
from task_tracker.extensions import db, migrate
from dotenv import load_dotenv
from task_tracker import models


load_dotenv()



def create_app(config_name: str) -> Flask:
    app = Flask(__name__)

    config_object = app_config.config_map[config_name]
    app.config.from_object(config_object)

    db.init_app(app)
    print("create_app called, app:", app.name)
    migrate.init_app(app, db)

    with app.app_context():
        print("DB URL at startup:", db.engine.url)


    from task_tracker.tasks import main_bp
    from task_tracker.tasks import auth_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)

    return app
