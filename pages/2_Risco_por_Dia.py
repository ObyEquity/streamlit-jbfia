# -*- coding: utf-8 -*-
"""
Created on Thu Jan 15 16:19:47 2026

@author: Ivan
"""

import streamlit as st
import pandas as pd


from auth.auth_guard import require_login
require_login()

from services.queries import (
    get_exposicao_ativo,
    get_datas_disponiveis,
    get_carteira_excel,
    get_exposicao_ativo_quebra,
    get_risk_metrics
)

# =========================================================
# Configuração da página
# =========================================================

st.set_page_config(
    page_title="Risco Diário",
    layout="wide"
)

st.title("Risco Diário")


datas = get_datas_disponiveis()

data_ref = st.selectbox(
    "Data de referência",
    datas,
    index=0
)


metrics = get_risk_metrics(data_ref)
metrics['net'], metrics['gross'],  = metrics['net'] *100, metrics['gross']*100,
metrics['beta_ajustado'], metrics['te_ex_ante'] =  metrics['beta_ajustado']*100, metrics['te_ex_ante']*100

view_metrics = metrics.copy().drop(columns = 'data_referencia')
view_metrics = view_metrics[view_metrics['fundo'] == 'JB'].drop(columns = 'fundo')

st.subheader("Métricas de risco")
st.dataframe(
    view_metrics,
    use_container_width=True,
    hide_index=True,
    column_config={
        "net": st.column_config.NumberColumn(
            "Exposição Net",
            format="%.1f%%"
        ),
        "gross": st.column_config.NumberColumn(
            "Exposição Gross",
            format="%.1f%%"
        ),
        "beta_ajustado": st.column_config.NumberColumn(
            "Exposição Beta",
            format="%.1f%%"
        ),
        "te_ex_ante": st.column_config.NumberColumn(
            "TE Ex-ante",
            format="%.1f%%"
        )
    }
)

exp = get_exposicao_ativo(data_ref)
cols_num = exp.select_dtypes(include="number").columns
exp[cols_num] = exp[cols_num] * 100

df_view_ativos = (
    exp
    .copy()
    .drop(columns="data_referencia")
    .loc[:, ["ativo_par", "subsetor", "exposure_net", "exposure_cash_net", "exposure_opcao","exposure", "beta_ajustado"]]
    .sort_values("exposure_net", ascending=False)
)

df_setor = (
    df_view_ativos
        .groupby("subsetor", as_index=False)
        .agg({
            "exposure_net": "sum",
            "exposure_cash_net": "sum",
            "exposure_opcao": "sum",
            "exposure": "sum",
            "beta_ajustado": "sum"
        })
        .sort_values("exposure_net", ascending=False)
)

st.subheader("Exposição por Setor")
st.dataframe(
    df_setor,
    use_container_width=True,
    hide_index=True,
    height=400,
    column_config={
        "subsetor": st.column_config.Column("Setor"),
        "exposure_net": st.column_config.NumberColumn(
            "Exposição Net",
            format="%.1f%%"
        ),
        "exposure_cash_net": st.column_config.NumberColumn(
            "Cash",
            format="%.1f%%"
        ),
        "exposure_opcao": st.column_config.NumberColumn(
            "Opção",
            format="%.1f%%"
        ),
        "exposure": st.column_config.NumberColumn(
            "Exposição",
            format="%.1f%%"
        ),
        "beta_ajustado": st.column_config.NumberColumn(
            "Beta",
            format="%.1f%%"
        ),
    }
)

st.subheader("Exposição por Ativo")
st.dataframe(
    df_view_ativos,
    use_container_width=True,
    hide_index=True,
    height=650,
    column_config={
        "exposure_net": st.column_config.NumberColumn(
            "Exposição Net",
            format="%.1f%%"
        ),
        "exposure_cash_net": st.column_config.NumberColumn(
            "Cash",
            format="%.1f%%"
        ),
        "exposure_opcao": st.column_config.NumberColumn(
            "Opção",
            format="%.1f%%"
        ),
        "exposure": st.column_config.NumberColumn(
            "Exposição",
            format="%.1f%%"
        ),
        "beta_ajustado": st.column_config.NumberColumn(
            "Beta",
            format="%.1f%%"
        ),
        "ativo_par": st.column_config.Column(
            "Ativo Chave"),
        "subsetor": st.column_config.Column(
            "Setor"),
    }
)