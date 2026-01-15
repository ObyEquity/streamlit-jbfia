import streamlit as st
from auth.login import login

st.set_page_config(
    page_title="Dashboard do Fundo",
    layout="wide"
)

# Controle de sessão
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    login()
    st.stop()

# Sidebar
st.sidebar.title("Dashboard do Fundo")
st.sidebar.success(f"Usuário: {st.session_state['user']}")

if st.sidebar.button("Logout"):
    st.session_state.clear()
    st.rerun()

st.markdown("""
## Visão Geral

Este painel apresenta informações confidenciais do fundo:
- Composição da carteira  
- Alocação setorial  
- Métricas de risco  

📌 **Uso restrito ao cliente autorizado.**
""")
