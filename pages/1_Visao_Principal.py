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
    get_pl_cotas,
    get_hist_medios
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
df_medios = get_hist_medios()
df_medios = df_medios[df_medios['data_referencia'] <= data_ref]
medios_dia = df = df_medios.sort_values('data_referencia').groupby('codigo_ativo').last().reset_index()

df_table = df_ativo[['codigo_ativo', 'ativo_par', 'subsetor','exposure', 'exposure_net']].merge(df_carteira[['codigo_ativo', 'quantidade_hoje', 'preco_hoje', 'financeiro']], on = 'codigo_ativo', how = 'left')
df_table = df_table.sort_values("exposure", key=abs, ascending=False)

pl_hist = get_pl_cotas()
aportes = pl_hist['resgates_aplicacoes'].sum()
pl_apt = f"R$ {aportes:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

try:
    df_pl = get_pl_cotas(data_ref)
    df_pl_1 = get_pl_cotas(d_1)
    
    pl = df_pl['pl'].values[0]
    cota = df_pl['cota'].values[0]
    cota_d1 = df_pl_1['cota'].values[0]
    
    rent_dia = cota / cota_d1 - 1
    rent_total = cota-1
    
    pl_fmt = f"R$ {pl:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    rent_fmt = f"{rent_dia:.2%}".replace(".", ",")
    rent_t_fmt = f"{rent_total:.2%}".replace(".", ",")
    
    st.subheader(f"💰 Patrimônio no dia: {pl_fmt}")
    st.write(f"Patrimônio aplicado: {pl_apt}")
    st.subheader(f"📈 Rentabilidade acumulada: {rent_t_fmt}")
    st.write(f"Rentabilidade do dia: {rent_fmt}")

except:
    st.write("PL e cota aguardando batimento do administrador")
    fin = df_carteira['financeiro'].sum()
    pl_fmt = f"R$ {fin:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    st.write(f"Prévia de patrimônio (não oficial): {pl_fmt}")
    st.write(f"Patrimônio aplicado: {pl_apt}")



df_client = df_table[df_table['exposure'] != 0].drop(columns = 'exposure_net')
df_client["exposure"] = df_client["exposure"] * 100
df_client = df_client.merge(medios_dia[['codigo_ativo','preco_medio']], on = 'codigo_ativo', how = 'left')
df_client['% vs médio'] = (df_client['preco_hoje'] / df_client['preco_medio'] - 1)*100

df_client_setor = df_setor[['subsetor', 'exposure']]
df_client_setor['exposure'] = df_client_setor['exposure'] * 100
df_client_setor = df_client_setor.sort_values("exposure", ascending=False)

df_view = df_client.rename(columns = {'codigo_ativo': 'Ativo',
                                      'ativo_par': 'Ativo Chave',
                                      'subsetor': 'Setor',
                                      'exposure': 'Exposição',
                                      'quantidade_hoje': 'Quantidade',
                                      'preco_hoje': 'Preço Fechamento',
                                      'financeiro': 'Financeiro',
                                      'preco_medio': 'Preço Médio'})

df_view["Financeiro"] = df_view["Financeiro"].map(lambda x: f"R$ {x:,.0f}")
df_view["Quantidade"] = df_view["Quantidade"].map(lambda x: f"{x:,.0f}")
df_view["Preço Fechamento"] = df_view["Preço Fechamento"].map(lambda x: f"{x:,.2f}")
df_view["Exposição"] = df_view["Exposição"].map(lambda x: f"{x:.1f}%")
df_view["Preço Médio"] = df_view["Preço Médio"].map(lambda x: f"{x:,.2f}")
df_view["% vs médio"] = df_view["% vs médio"].map(lambda x: f"{x:.1f}%")

st.subheader("Exposição por Ativo")

html_table = df_view.to_html(
    index=False,
    classes="custom-table"
)

st.markdown(
    """
    <style>
    table.custom-table {
        width: 100%;
        border-collapse: collapse;
    }

    table.custom-table th {
        text-align: center;
        padding: 8px;
        font-weight: 600;
        background-color: #f5f5f5;
    }

    table.custom-table td {
        text-align: center;
        padding: 6px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(html_table, unsafe_allow_html=True)

df_view_setor = df_client_setor.rename(columns={
    "subsetor": "Setor",
    "exposure": "Exposição"
})

df_view_setor["Exposição"] = df_view_setor["Exposição"].map(
    lambda x: f"{x:.1f}%"
)

st.subheader("Exposição por Setor")

html_table_setor = df_view_setor.to_html(
    index=False,
    classes="custom-table setor-table"
)

st.markdown(
    """
    <style>
    table.custom-table {
        width: 100%;
        border-collapse: collapse;
    }

    table.setor-table {
        width: auto;
    }

    table.custom-table th {
        text-align: center;
        padding: 8px;
        font-weight: 600;
        background-color: #f5f5f5;
    }

    table.custom-table td {
        text-align: center;
        padding: 6px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(html_table_setor, unsafe_allow_html=True)
