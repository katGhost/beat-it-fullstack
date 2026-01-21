from flask import request, redirect, url_for, session, g, jsonify
from api.extensions import jwt, db, bcrypt
from api.wsgi import app
from api.models.models import User
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
import os
import secrets, json, string
from urllib.parse import urlencode
from api.helpers import PROVIDERS
from api.routes.auth import auth

"""@auth.route('/users', methods=['GET'])
@jwt_required()
def get_name():
    #username = request.form.get('')
    user_id = get_jwt_identity()
    user = User.query.filter_by(id=user_id).first()

    #check if any user exists
    if not user:
        return jsonify({'msg': 'No user added yet'})
    else:
        return jsonify({'msg': 'User found', 'username': User.username})"""


# Register/Signup route
@auth.route('/signup', methods=['POST'])
def signup():
    data = request.get_json() or {}
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    
    if not username or not email or not password:
        return jsonify({'msg': 'All fields are required!'}), 400
    
    # look for user in db is user exists -> look by username
    user = User.query.filter_by(username=username).first()
    if user:
        return jsonify({'msg': 'User already exists!'}), 409
    
    # hash
    hash = bcrypt.generate_password_hash(password).decode("utf-8")
    
    # create new user
    new_user = User(username=username, email=email, password_hash=hash) #type: ignore

    # add new user to the db
    db.session.add(new_user)
    db.session.commit()

    # JSON data
    return jsonify({
        "success": True,
        "user": {
            "id": new_user.id,
            "username": new_user.username,
            "email": new_user.email,
        }
    }), 201

"""Login"""
@auth.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}

    # user input fields
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    # print user details
    print('Received data:', username , password)

    # get user if user in db
    # allow login not only by username, also by email
    user = User.query.filter((User.username==username) | (User.email==email)).first()

    if not user:
        return jsonify({'msg': 'Invalid username or password'}), 401
    
    if user and bcrypt.check_password_hash(user.password_hash, password):
        # Give user access token
        access_token = create_access_token(identity=str(user.id))
        
        return jsonify({
            'msg': 'Login Success!',
            'success': True,
            'access_token': access_token,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
            }
        })
    else:
        return jsonify({'msg': 'Login failed'}), 401

"""Spotify authorization"""
@auth.route('/auth/login/<provider>', methods=['GET'])
#@jwt_required()
def oauth_login(provider):
    provider = provider.lower()
    config = PROVIDERS.get(provider)
    
    if not config:
        return jsonify({'error': 'Unsupported provider!'}), 400
    
    
    # Autdiomack does not need OAuth
    # Audiomack will be adjusted later
    if not config.get('requires_oauth'):
        return jsonify({
            'msg': f'{provider} does not require OAuth for basic access',
            'provider': provider
        }), 200

    # Client info
    CLIENT_ID = os.getenv(f'{provider.upper()}_CLIENT_ID')
    REDIRECT_URI = os.getenv(f'{provider.upper()}_REDIRECT_URI')

    if not CLIENT_ID or not REDIRECT_URI:
        return jsonify({''
            'error': 'Client credentials are not set properly.'
        }), 500
    
    # CSRF protection
    state = ''.join(
        secrets.choice(string.ascii_uppercase + string.digits) for _ in range(16)
    )

    # scope -> request authorization from the user
    scope = 'user-read-private user-read-email'

    # auhtheticattion request params
    request_params = {
        'response_type': 'code',
        'client_id': CLIENT_ID,
        'redirect_uri': REDIRECT_URI,
        'scope': scope,
    }

    # Good for spotify --> will ont be neccessary for Deezer, ...etc.
    if config.get('scope'):
        request_params['scope'] = config[scope]

    auth_url = f'{config['auth_url']}?{urlencode(request_params)}'
    return jsonify({
        'auth_url': auth_url,
        'provider': provider
    })

# get the OAuth access_token
def get_oauth_access_token():
    return jsonify({})

# callback
@auth.route('/callback', methods=['GET'])
def callback():
    return jsonify({})


"""Logout"""
@auth.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    session.clear()


# When entity is not authorized
@auth.route('/unauthorized', methods=['GET', 'POST'])
def unauthorized():
    ...
    return jsonify({'message': 'Who daF you are?'}), 401

