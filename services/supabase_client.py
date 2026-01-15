
import streamlit as st
from supabase import create_client


@st.cache_resource
def get_supabase():
    url = st.secrets["supabase"]["url"]
    key = st.secrets["supabase"]["key"]

    if not url or not key:
        raise RuntimeError("Credenciais do Supabase não configuradas")

    return create_client(url, key)
