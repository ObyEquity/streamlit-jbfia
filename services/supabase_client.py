
import streamlit as st
from supabase import create_client


def _login(client):
    cfg = st.secrets["supabase"]
    client.auth.sign_in_with_password({"email": cfg["dash_email"], "password": cfg["dash_password"]})


@st.cache_resource
def _client():
    cfg = st.secrets["supabase"]
    if not cfg.get("url") or not cfg.get("key") or not cfg.get("dash_email") or not cfg.get("dash_password"):
        raise RuntimeError("Credenciais do Supabase não configuradas")
    client = create_client(cfg["url"], cfg["key"])   # chave publica (anon/publishable)
    _login(client)
    return client


def get_supabase():
    """Retorna o cliente logado como usuario de servico do app JB.
    A cada chamada confere a sessao: se expirou ou caiu, faz login de novo
    (sem isso, o cliente volta a consultar como 'anon' e o RLS devolve vazio)."""
    client = _client()
    try:
        sessao = client.auth.get_session()   # renova o token se estiver vencido
    except Exception:
        sessao = None
    if sessao is None:
        _login(client)
    return client
