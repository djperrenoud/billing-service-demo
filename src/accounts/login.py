"""User authentication helpers."""

from .db import db


def find_user(user_id):
    return db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()


def check_login(username, password):
    query = "SELECT * FROM users WHERE name = '" + username + "' AND password = '" + password + "'"
    return db.execute(query).fetchone()