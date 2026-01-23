import streamlit as st
import pandas as pd


from auth.auth_guard import require_login
require_login()

from services.queries import (
    get_exposicao_ativo,
    get_datas_disponiveis,
    get_carteira_excel,
    get_exposicao_ativo_quebra,
    get_exposicao_setor,
    get_pl_cotas
)

# =========================================================
# Configuração da página
# =========================================================

st.set_page_config(
    page_title="Visão da Carteira",
    layout="wide"
)

st.title("📊 Carteira JB Ações")


datas = get_datas_disponiveis()

data_ref = st.selectbox(
    "Data de referência",
    datas,
    index=0
)

d_1 = datas[datas.index(data_ref) +1]

df_ativo = get_exposicao_ativo_quebra(data_ref)
df_carteira = get_carteira_excel(data_ref)
df_setor = get_exposicao_setor(data_ref)

df_table = df_ativo[['codigo_ativo', 'ativo_par', 'subsetor','exposure', 'exposure_net']].merge(df_carteira[['codigo_ativo', 'quantidade_hoje', 'preco_hoje', 'financeiro']], on = 'codigo_ativo', how = 'left')
df_table = df_table.sort_values("exposure", key=abs, ascending=False)


try:
    df_pl = get_pl_cotas(data_ref)
    df_pl_1 = get_pl_cotas(d_1)
    
    pl = df_pl['pl'].values[0]
    cota = df_pl['cota'].values[0]
    cota_d1 = df_pl_1['cota'].values[0]
    
    rent_dia = cota / cota_d1 - 1
    
    pl_fmt = f"R$ {pl:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    rent_fmt = f"{rent_dia:.2%}".replace(".", ",")
    
    st.subheader(f"💰 Patrimônio no dia: {pl_fmt}")
    st.subheader(f"📈 Rentabilidade no dia: {rent_fmt}")

except:
    st.write("PL e cota aguardando batimento do administrador")
    fin = df_carteira['financeiro'].sum()
    pl_fmt = f"R$ {fin:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    st.write(f"Prévia de patrimônio (não oficial): {pl_fmt}")




df_client = df_table[df_table['exposure'] != 0].drop(columns = 'exposure_net')
df_client["exposure"] = df_client["exposure"] * 100
df_client_setor = df_setor[['subsetor', 'exposure']]
df_client_setor['exposure'] = df_client_setor['exposure'] * 100
df_client_setor = df_client_setor.sort_values("exposure", ascending=False)


st.subheader("Exposição por Ativo")
st.dataframe(
    df_client,
    use_container_width=True,
    hide_index=True,
    height=650,
    column_config={
        "financeiro": st.column_config.NumberColumn(
            "Financeiro",
            format="R$ %.0f"
        ),
        "quantidade_hoje": st.column_config.NumberColumn(
            "Quantidade Hoje",
            format="%.0f"
        ),
        "exposure": st.column_config.NumberColumn(
            "Exposição",
            format="%.1f%%"
        ),
        "ativo_par": st.column_config.Column(
            "Ativo Chave"),
        "subsetor": st.column_config.Column(
            "Setor"),
        "codigo_ativo": st.column_config.Column(
            "Ativo"),
        "preco_hoje": st.column_config.NumberColumn(
            "Preço Fechamento")
    }
)


st.subheader("Exposição por Setor")
st.dataframe(
    df_client_setor,
    use_container_width=False,
    hide_index=True,
    height=600,
    column_config={
        "exposure": st.column_config.NumberColumn(
            "Exposição",
            format="%.1f%%"
        ),
        "subsetor": st.column_config.Column(
            "Setor")
    }
)