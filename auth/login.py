import streamlit as st
import hashlib

def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

def login():
    st.title("Login")

    user = st.text_input("Usuário")
    password = st.text_input("Senha", type="password")

    users = st.secrets["users"]

    if st.button("Entrar"):
        if user in users:
            if hash_password(password) == users[user]:
                st.session_state["authenticated"] = True
                st.session_state["user"] = user
                st.rerun()
            else:
                st.error("Usuário ou senha inválidos")
        else:
            st.error("Usuário ou senha inválidos")