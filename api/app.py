import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from api.extensions import db, migrate, jwt
from api.routes.core import core
from api.routes.auth import auth
from api.routes.user import user

def create_app():
    app = Flask(__name__)

    # configurations
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///app.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Enable cors
    CORS(
        app,
        supports_credentials=True, 
        resources={
            r"/api/*": {"origins": "http://localhost:3000"},
            r"/auth/login": {"origins": "http://localhost:3000"},
        },
        allow_headers=["Content-Type", "Authorization"],
        methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    )

    """@app.before_request
    def before_request():
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            'Access-Control-Allow-Headers': ['Content-Type', 'Authorization']
        }

        if request.method.lower == 'options':
            return jsonify({headers}), 200"""


    # Initializations
    db.init_app(app)
    jwt.init_app(app)

    # blueprint apps registration
    app.register_blueprint(core, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/auth/')
    app.register_blueprint(user, url_prefix='/api/')

    migrate.init_app(app, db)

    return app
