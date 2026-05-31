"""User class + carga desde sesión."""
from flask import session
from flask_login import UserMixin


class User(UserMixin):
    def __init__(self, id, name, email, picture=None, is_admin=False):
        self.id = id
        self.name = name
        self.email = (email or "").lower()
        self.picture = picture
        self.is_admin = is_admin


def load_user_from_session(user_id):
    ud = session.get("user_data")
    if ud and str(ud.get("id")) == str(user_id):
        return User(
            id=ud["id"],
            name=ud["name"],
            email=ud["email"],
            picture=ud.get("picture"),
            is_admin=bool(ud.get("is_admin")),
        )
    return None
