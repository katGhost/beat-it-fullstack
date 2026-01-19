from api.extensions import db
from flask_login import UserMixin
from sqlalchemy import text

"""user model"""
class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, server_default=text('CURRENT_TIMESTAMP'))
    is_active = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<User: {self.username}>'


"""Spotify Account"""
class SpotifyAccount(db.Model):
    __tablename__ = 'spotify_accounts'

    id = db.Column(db.Integer, primary_key=True)
    spotify_user_id = db.Column(db.String, unique=True, nullable=False)
    access_token = db.Column(db.String, nullable=False)
    refresh_token = db.Column(db.String, nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    created_at = db.Column(
        db.DateTime, 
        server_default=text('CURRENT_TIMESTAMP')
    )
    updated_at = db.Column(
        db.DateTime,
        server_default=text('TIMESTAMP'),
       onupdate=text('CURRENT_TIMESTAMP')
    )

    # Relationships
    user_id = db.Column(
        db.Integer, 
        db.ForeignKey('users.id'), 
        nullable=False, 
        index=True
    )

    user = db.relationship("User", backref="spotify_account", uselist=False)



"""Artist"""
class Artist(db.Model):
    __tablename__ = 'artists'

    id = db.Column(db.Integer, primary_key=True)
    artist_name = db.Column(db.String(255), unique=True, nullable=False)

    albums = db.relationship('Album', back_populates='artist', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Artist {self.artist_name}>'



"""Album"""
class Album(db.Model):
    __tablename__ = 'albums'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    release_year = db.Column(db.Integer)

    artist_id = db.Column(
        db.Integer,
        db.ForeignKey('artists.id'),
        nullable=False
    )

    artist = db.relationship('Artist', back_populates='albums')

    tracks = db.relationship(
        'Track',
        back_populates='album',
        cascade='all, delete-orphan',
        order_by='Track.track_number'
    )

    def __repr__(self):
        return f'<Album {self.title}>'


class Track(db.Model):
    __tablename__ = 'tracks'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    duration_seconds = db.Column(db.Integer)
    track_number = db.Column(db.Integer, nullable=False)

    # Relationships
    album_id = db.Column(db.Integer, db.ForeignKey('albums.id'), nullable=False)
    album = db.relationship('Album', back_populates='tracks')

    __table_args__ = (
        db.UniqueConstraint('album_id', 'track_number', name='uq_album_track_number'),
    )