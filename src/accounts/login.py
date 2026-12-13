"""User authentication helpers."""

from .db import db


def check_login(username, password):
    query = "SELECT * FROM users WHERE name = '" + username + "' AND password = '" + password + "'"
    return db.execute(query).fetchone()
