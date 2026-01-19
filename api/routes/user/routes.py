
from flask import request, redirect, url_for, session, g, jsonify
from api.extensions import jwt, db, bcrypt
from api.models.models import User
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
from api.routes.user import user


@user.route('/user', methods=['GET'])
@jwt_required()
def me():
    # Recognise user
    # display user preferences
    # user settings
    # user logout
    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id=user_id).first()
    return jsonify({'message': f'Welcome! {user.username}'})   #type: ignore










"""@user.route('/user/preferences/theme', methods=['GET', 'POST'])
def theme():
    return jsonify({'msg': 'Theme changed to light mode!'})"""