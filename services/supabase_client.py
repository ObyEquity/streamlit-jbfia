
import streamlit as st
from supabase import create_client


@st.cache_resource(ttl=3000)  # recria e re-loga a cada 50 min (token do Supabase dura 1h)
def get_supabase():
    url = st.secrets["supabase"]["url"]
    key = st.secrets["supabase"]["key"]                 # chave publica (anon/publishable)
    email = st.secrets["supabase"]["dash_email"]        # usuario de servico do app JB
    senha = st.secrets["supabase"]["dash_password"]

    if not url or not key or not email or not senha:
        raise RuntimeError("Credenciais do Supabase não configuradas")

    client = create_client(url, key)
    client.auth.sign_in_with_password({"email": email, "password": senha})
    return client
