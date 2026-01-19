from flask import Blueprint

user = Blueprint('user', __name__)

from api.routes.user import routes