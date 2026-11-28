#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""

"""
import streamlit as st
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


@st.cache_data
def load_data():
    return pd.read_csv("data_tpt_ipm_2020_2024.csv")


df = load_data()

st.header("Data TPT dan IPM Indonesia")
st.caption("Data mentah dari BPS, bisa difilter berdasarkan provinsi dan tahun.")

# --- Filter ----
col1, col2 = st.columns(2)

provinsi_list = sorted(df["Provinsi"].unique())
pilih_provinsi = col1.multiselect("provinsi", provinsi_list, default=[])

tahun_min, tahun_max = int(df["Tahun"].min()), int(df["Tahun"].max())
pilih_tahun = col2.slider("Rentang Tahun", tahun_min, tahun_max, (tahun_min, tahun_max))

data = df[df["Tahun"].between(*pilih_tahun)]
if pilih_provinsi:
    data = data[data["Provinsi"].isin(pilih_provinsi)]

# --- Ringkasan ----
m1, m2, m3 = st.columns(3)
m1.metric("Jumlah Baris", len(data))
m2.metric("Rata-rata TPT", f'{data["TPT"].mean():.2f}%')
m3.metric("Rata-rata IPM", f'{data["IPM"].mean():.2f}')

# --- Tabel ----
st.dataframe(data, use_container_width=True, hide_index=True)

st.download_button(
    "Download data (CSV)",
    data.to_csv(index=False).encode("utf-8"),
    file_name="data_tpt_ipm_filter.csv",
    mime="text/csv",
)

with st. expander("Statistik deskriptig"):
    st.write(data[["TPT", "IPM"]].describe())
                              
st.write(df)

