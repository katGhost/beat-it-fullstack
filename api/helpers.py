
"""Environment variables and constants for OAuth providers"""
# Spotify API endpoints
SPOTIFY_AUTH_URL = 'https://accounts.spotify.com/authorize'
SPOTIFY_TOKEN_URL = 'https://accounts.spotify.com/api/token'
SPOTIFY_ME_URL = 'https://api.spotify.com/v1/me'

# Deezer API endpoints
DEEZER_AUTH_URL = 'https://connect.deezer.com/oauth/auth.php'
DEEZER_TOKEN_URL = 'https://connect.deezer.com/oauth/access_token.php'

# Audiomack API endpoints // no tokens required
AUDIOMACK_AUTH_URL = 'https://www.audiomack.com/oauth/authorize'
# AUDIOMACK_URL


# OAuth providers config
PROVIDERS = {
    "spotify": {
        "auth_url": SPOTIFY_AUTH_URL,
        "scope": "user-read-private user-read-email",
    },
    # Deezer often doesn’t need scopes  
    "deezer": {
        "auth_url": DEEZER_AUTH_URL,
        "scope": None,  
        "requires_oauth": True
    },
    # Audiomack def no scope
    "audiomack": {
        "auth_url": AUDIOMACK_AUTH_URL,
        "scope": None,
        "requires_oauth": False,
    }
}