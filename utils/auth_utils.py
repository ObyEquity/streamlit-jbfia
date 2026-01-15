import hashlib
import streamlit as st

def check_login(user, password):
    users = st.secrets.get("users", {})

    password_hash = hashlib.md5(password.encode()).hexdigest()
    return users.get(user) == password_hash

