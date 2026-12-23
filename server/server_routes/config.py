import os
from datetime import datetime, timedelta, timezone
from flask import request, jsonify
import logging
from functools import wraps
import jwt
from google.cloud import firestore


SECRET_KEY = os.getenv('SECRET_KEY', 'fallback_super_secret_key')
firestore_client = firestore.Client(project='enkel-laering')

# Self-signup course accounts. Their tokens carry kind="learner" and only work on @learner_required routes.
LEARNER_KIND = 'learner'


def generate_token(user_id, kind=None):
    payload = {
        'user_id': user_id,
        'exp': datetime.now(timezone.utc) + timedelta(hours=1),  # Token expiration
        'iat': datetime.now(timezone.utc)
    }
    if kind:
        payload['kind'] = kind
    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
    logging.info(f"Generated token for user_id {user_id}")
    if isinstance(token, bytes):
        token = token.decode('utf-8')
    return token


def _decode_payload(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        logging.info(f"Decoded token for user_id {payload.get('user_id')}")
        return payload
    except jwt.ExpiredSignatureError:
        logging.warning("Token has expired.")
        return None
    except jwt.InvalidTokenError:
        logging.warning("Invalid token.")
        return None


def decode_token(token):
    payload = _decode_payload(token)
    return payload.get('user_id') if payload else None


def _request_token_payload():
    """Returns (payload, None) for a valid bearer token, else (None, error response)."""
    token = None
    # JWT is expected in the Authorization header
    if 'Authorization' in request.headers:
        auth_header = request.headers['Authorization']
        parts = auth_header.split()
        if len(parts) == 2 and parts[0].lower() == 'bearer':
            token = parts[1]

    if not token:
        logging.warning("Token is missing in the request.")
        return None, (jsonify({'error': 'Token is missing!'}), 401)

    payload = _decode_payload(token)
    if not payload or not payload.get('user_id'):
        logging.warning("Token is invalid or expired.")
        return None, (jsonify({'error': 'Token is invalid or expired!'}), 401)
    return payload, None


def optional_user_id():
    """The user_id of a valid parent/teacher/admin bearer token, else None. For public routes that show admins more."""
    payload, error = _request_token_payload()
    if error or payload.get('kind') == LEARNER_KIND:
        return None
    return payload['user_id']


def admin_or_scheduler(f):
    """Scheduled jobs (email sends, clean-ups): an admin's token, or the Cloud Tasks/Scheduler OIDC token."""
    via_oidc = verify_cloud_tasks_oidc(f)

    @wraps(f)
    def decorated(*args, **kwargs):
        from db.gets import is_admin  # local import: config is imported before the db layer
        user_id = optional_user_id()
        if user_id:
            if not is_admin(user_id):
                return jsonify({'error': 'Forbidden'}), 403
            return f(*args, **kwargs)
        return via_oidc(*args, **kwargs)

    return decorated


def token_required(f):
    """Parent, teacher and admin routes. Rejects learner tokens."""
    @wraps(f)
    def decorated(*args, **kwargs):
        payload, error = _request_token_payload()
        if error:
            return error
        if payload.get('kind') == LEARNER_KIND:
            logging.warning("Learner token used on a token_required route.")
            return jsonify({'error': 'Forbidden'}), 403

        # Pass the user_id to the route function
        return f(payload['user_id'], *args, **kwargs)

    return decorated


def learner_required(f):
    """Course (/kurs) routes. Accepts only learner tokens."""
    @wraps(f)
    def decorated(*args, **kwargs):
        payload, error = _request_token_payload()
        if error:
            return error
        if payload.get('kind') != LEARNER_KIND:
            return jsonify({'error': 'Forbidden'}), 403
        return f(payload['user_id'], *args, **kwargs)

    return decorated


TASKS_INVOKER_SA = os.getenv("TASKS_INVOKER_SA", "")
SERVICE_URL = os.getenv("SERVICE_URL", "")


def verify_cloud_tasks_oidc(f):
    """Verifies the OIDC token Cloud Tasks attaches to its HTTP task requests."""
    @wraps(f)
    def decorated(*args, **kwargs):
        from google.oauth2 import id_token
        from google.auth.transport import requests as google_requests

        auth_header = request.headers.get('Authorization', '')
        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            logging.warning("Cloud Tasks OIDC token missing from request.")
            return jsonify({'error': 'Unauthorized'}), 401

        token = parts[1]
        try:
            claims = id_token.verify_oauth2_token(
                token, google_requests.Request(), audience=SERVICE_URL
            )
        except Exception as e:
            logging.warning(f"Invalid Cloud Tasks OIDC token: {e}")
            return jsonify({'error': 'Unauthorized'}), 401

        if claims.get('email') != TASKS_INVOKER_SA or not claims.get('email_verified'):
            logging.warning(f"Unexpected Cloud Tasks OIDC token issuer: {claims.get('email')}")
            return jsonify({'error': 'Unauthorized'}), 401

        return f(*args, **kwargs)

    return decorated

