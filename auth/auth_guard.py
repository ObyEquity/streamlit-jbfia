import streamlit as st

def require_login():
    if not st.session_state.get("authenticated", False):
        st.error("Acesso restrito. Faça login.")
        st.stop()