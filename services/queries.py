# -*- coding: utf-8 -*-
"""
Created on Thu Jan 15 11:48:51 2026

@author: Ivan
"""
import pandas as pd
from services.supabase_client import get_supabase
fundo = 'JB'

def get_pl_cotas(data_referencia = None):
    supabase = get_supabase()

    query = (
        supabase
        .schema("exclusivos")
        .table("db_pl_fundos")
        .select("*")
    )

    if data_referencia:
        query = query.eq("data_referencia", data_referencia)

    response = query.execute()
    df = pd.DataFrame(response.data)
    df = df[df['fundo'] == fundo]

    return df


def get_exposicao_ativo(data_referencia = None):
    supabase = get_supabase()

    query = (
        supabase
        .schema("exclusivos")
        .table("vw_jb_exposicao_ativo")
        .select("*")
    )

    if data_referencia:
        query = query.eq("data_referencia", data_referencia)

    response = query.execute()

    return pd.DataFrame(response.data)

def get_exposicao_setor(data_referencia = None):
    supabase = get_supabase()

    query = (
        supabase
        .schema("exclusivos")
        .table("vw_jb_exposicao_setor")
        .select("*")
    )

    if data_referencia:
        query = query.eq("data_referencia", data_referencia)

    response = query.execute()

    return pd.DataFrame(response.data)

def get_exposicao_ativo_quebra(data_referencia = None):
    supabase = get_supabase()

    query = (
        supabase
        .schema("exclusivos")
        .table("db_exposicao_ativos")
        .select("*")
    )

    if data_referencia:
        query = query.eq("data_referencia", data_referencia)

    response = query.execute()
    df = pd.DataFrame(response.data)
    df = df[df['fundo'] == fundo]

    return df

def get_datas_disponiveis():
    supabase = get_supabase()

    response = (
        supabase
        .schema("exclusivos")
        .table("vw_jb_exposicao_ativo")
        .select("data_referencia")
        .execute()
    )

    return sorted(
        {row["data_referencia"] for row in response.data},
        reverse=True
    )

def get_carteira_excel(data_referencia = None):
    supabase = get_supabase()

    query = (
        supabase
        .schema("exclusivos")
        .table("db_carteiras_excel")
        .select("*")
    )

    if data_referencia:
        query = query.eq("data_referencia", data_referencia)

    response = query.execute()
    df = pd.DataFrame(response.data)
    df = df[df['fundo'] == fundo]

    return df

def get_risk_metrics(data_referencia = None):
    supabase = get_supabase()

    query = (
        supabase
        .schema("exclusivos")
        .table("db_risk_metrics")
        .select("*")
    )

    if data_referencia:
        query = query.eq("data_referencia", data_referencia)

    response = query.execute()
    df = pd.DataFrame(response.data)
    df = df[df['fundo'] == fundo]

    return df

def get_hist_medios(data_referencia = None):
    supabase = get_supabase()

    query = (
        supabase
        .schema("exclusivos")
        .table("db_preco_medio_calc")
        .select("*")
    )

    if data_referencia:
        query = query.eq("data_referencia", data_referencia)

    response = query.execute()
    df = pd.DataFrame(response.data)
    df = df[df['fundo'] == fundo]

    return df