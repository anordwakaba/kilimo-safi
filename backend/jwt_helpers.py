from functools import wraps

from flask import request
from flask_jwt_extended import (
    get_jwt_identity,
    verify_jwt_in_request,
)

from config import db
from models import User


def jwt_current_user():
    """Return the authenticated user from the JWT identity."""
    try:
        user_id = get_jwt_identity()
    except Exception:
        return None

    if not user_id:
        return None

    user = db.session.get(User, int(user_id))

    if user and not user.is_approved:
        return None

    return user


def jwt_login_required(fn):
    """Require a valid JWT access token."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            verify_jwt_in_request()
        except Exception:
            return {"error": "Please log in"}, 401

        user = jwt_current_user()

        if not user:
            return {"error": "Please log in"}, 401

        return fn(*args, **kwargs)

    return wrapper


def jwt_admin_required(fn):
    """Require a valid JWT belonging to an admin."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            verify_jwt_in_request()
        except Exception:
            return {"error": "Please log in"}, 401

        user = jwt_current_user()

        if not user:
            return {"error": "Please log in"}, 401

        if user.role != "admin":
            return {"error": "Admins only"}, 403

        return fn(*args, **kwargs)

    return wrapper
