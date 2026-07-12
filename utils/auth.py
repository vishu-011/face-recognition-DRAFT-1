"""and Streamlit session state management."""

import streamlit as st
from typing import Optional, Dict

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from database import DatabaseManager
from utils.helpers import hash_password, verify_password
from utils.logger import get_logger

log = get_logger("auth")

# Default admin credentials seeded on first run
_DEFAULT_ADMIN_USER = "admin"
_DEFAULT_ADMIN_PASS = "admin123"
_DEFAULT_ADMIN_NAME = "System Administrator"


class AuthManager:
    """Handles user authentication and role-based access."""

    def __init__(self):
        self.db = DatabaseManager()
        self._seed_admin()

    def _seed_admin(self):
        """Create default admin account if no users exist."""
        if not self.db.get_all_users():
            pw_hash, salt = hash_password(_DEFAULT_ADMIN_PASS)
            self.db.add_user(
                username=_DEFAULT_ADMIN_USER,
                password_hash=pw_hash,
                salt=salt,
                role="admin",
                full_name=_DEFAULT_ADMIN_NAME,
            )
            log.info("Default admin account created")

    def login(self, username: str, password: str) -> Optional[Dict]:
        """
        Validate credentials and set session state.

        Returns:
            User dict on success, None on failure.
        """
        user = self.db.get_user(username)
        if user is None:
            student = self.db.get_student(username)
            if student and password == "password123":
                self.register_user(username, password, role="student", full_name=student["name"])
                user = self.db.get_user(username)
            else:
                log.warning("Login failed — user not found: %s", username)
                return None

        if not verify_password(password, user["password_hash"], user["salt"]):
            log.warning("Login failed — wrong password: %s", username)
            return None

        # Set session state
        st.session_state["authenticated"] = True
        st.session_state["username"] = user["username"]
        st.session_state["role"] = user["role"]
        st.session_state["full_name"] = user["full_name"]
        log.info("Login successful: %s (%s)", username, user["role"])
        return user

    def logout(self):
        """Clear authentication session state."""
        for key in ["authenticated", "username", "role", "full_name"]:
            st.session_state.pop(key, None)
        log.info("User logged out")

    @staticmethod
    def is_authenticated() -> bool:
        return st.session_state.get("authenticated", False)

    @staticmethod
    def get_current_user() -> Optional[str]:
        return st.session_state.get("username")

    @staticmethod
    def get_current_role() -> Optional[str]:
        return st.session_state.get("role")

    @staticmethod
    def is_admin() -> bool:
        return st.session_state.get("role") == "admin"

    def register_user(self, username: str, password: str,
                      role: str = "teacher", full_name: str = "") -> bool:
        """Register a new user account."""
        pw_hash, salt = hash_password(password)
        return self.db.add_user(username, pw_hash, salt, role, full_name)

    def change_password(self, username: str, new_password: str) -> bool:
        """Change a user's password."""
        user = self.db.get_user(username)
        if not user:
            return False
        pw_hash, salt = hash_password(new_password)
        conn = self.db._get_conn()
        conn.execute(
            "UPDATE users SET password_hash = ?, salt = ? WHERE username = ?",
            (pw_hash, salt, username),
        )
        conn.commit()
        log.info("Password changed for: %s", username)
        return True
