from flask import Flask
from flask_cors import CORS
from .config import Config
from .database import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    # Teardown context
    app.teardown_appcontext(db.close_db)

    # Register Blueprints
    from .routes.tool_routes import tool_bp
    # from .routes.auth_routes import auth_bp (Implement Auth similarly)
    
    app.register_blueprint(tool_bp)
    # app.register_blueprint(auth_bp)

    return app