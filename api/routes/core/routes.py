from flask import request, redirect, url_for, session, g, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from api.routes.core import core
from api.models.models import User


@core.route('/api/home', methods=['GET'])
@jwt_required()
def index():
    """Home page -> redirects based on auth status"""
    #print("AUTH HEADER:", request.headers.get("Authorization"))

    """Dashboard by default calls the Audiomack API tracklist
        Users will only see and play tracks when logged in
    """
    

    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id=user_id).first()
    return jsonify({'message': f'Welcome! {user.username}'})    #type: ignore


"""Create an endpoint for navifgation bar"""
def navigate():
    ...

"""Endpoint for pulling artists"""
def artists():
    ...