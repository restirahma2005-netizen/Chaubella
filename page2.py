#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""

"""
import streamlit as st
import pandas as pd
from utils import hero, show_table 


@st.cache_data
def load_data():
    return pd.read_csv("data_tpt_ipm_2020_2024.csv")


df = load_data()

hero("📊Data TPT dan IPM Indonesia", "Data mentah dari BPS, bisa difilter berdasarkan provinsi dan tahun.")

# --- Filter ----
col1, col2 = st.columns(2)

provinsi_list = sorted(df["Provinsi"].unique())
pilih_provinsi = col1.multiselect("provinsi", provinsi_list, default=[])

tahun_min, tahun_max = int(df["Tahun"].min()), int(df["Tahun"].max())
pilih_tahun = col2.slider("Rentang Tahun", tahun_min, tahun_max, (tahun_min, tahun_max))

# --- Pencarian Provinsi ---
cari = st.text_input("🔍 Cari Provinsi", placeholder="Masukkan nama provinsi...")

data = df[df["Tahun"].between(*pilih_tahun)]

if pilih_provinsi:
    data = data[data["Provinsi"].isin(pilih_provinsi)]

if cari:
    data = data[data["Provinsi"].str.contains(cari, case=False, na=False)]

# --- Ringkasan ----
m1, m2, m3 = st.columns(3)
m1.metric("Jumlah Baris", len(data))
m2.metric("Rata-rata TPT", f'{data["TPT"].mean():.2f}%')
m3.metric("Rata-rata IPM", f'{data["IPM"].mean():.2f}')

# --- Statistik Tertinggi dan Terendah ---

st.subheader("🏆 Statistik Tertinggi dan Terendah")

a, b, c, d = st.columns(4)

if not data.empty:
    max_tpt = data.loc[data["TPT"].idxmax()]
    min_tpt = data.loc[data["TPT"].idxmin()]
    max_ipm = data.loc[data["IPM"].idxmax()]
    min_ipm = data.loc[data["IPM"].idxmin()]

    a.metric("TPT Tertinggi", f'{max_tpt["TPT"]:.2f}%',
             max_tpt["Provinsi"])

    b.metric("TPT Terendah", f'{min_tpt["TPT"]:.2f}%',
             min_tpt["Provinsi"])

    c.metric("IPM Tertinggi", f'{max_ipm["IPM"]:.2f}',
             max_ipm["Provinsi"])

    d.metric("IPM Terendah", f'{min_ipm["IPM"]:.2f}',
             min_ipm["Provinsi"])
else:
    st.warning("Data tidak ditemukan.")

# --- Tabel ----

st.subheader("📋 Tabel Data TPT dan IPM")

def kategori_ipm(nilai):
    if nilai < 60:
        return "Rendah"
    elif nilai < 70:
        return "Sedang"
    elif nilai < 80:
        return "Tinggi"
    else:
        return "Sangat Tinggi"

data_tabel = data.copy()

data_tabel["Kategori IPM"] = data_tabel["IPM"].apply(kategori_ipm)

show_table(data_tabel, hide_index=True)

st.download_button(
    "📥Download data (CSV)",
    data.to_csv(index=False).encode("utf-8"),
    file_name="data_tpt_ipm_filter.csv",
    mime="text/csv",
)

# --- Download Excel ---
from io import BytesIO

buffer = BytesIO()

with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
    data_tabel.to_excel(writer, index=False, sheet_name="Data TPT IPM")

st.download_button(
    "📊 Download data (Excel)",
    data=buffer.getvalue(),
    file_name="data_tpt_ipm_filter.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)

with st.expander("Statistik deskriptif"):
    st.write(data[["TPT", "IPM"]].describe())

# --- Informasi Dataset ---

with st.expander("ℹ️ Informasi Dataset"):

    col1, col2, col3 = st.columns(3)

    col1.metric("Jumlah Provinsi", df["Provinsi"].nunique())

    col2.metric("Periode Awal", df["Tahun"].min())

    col3.metric("Periode Akhir", df["Tahun"].max())

    st.write("**Sumber Data:** Badan Pusat Statistik (BPS)")

    st.write("**Variabel:**")
    st.write("- Tingkat Pengangguran Terbuka (TPT)")
    st.write("- Indeks Pembangunan Manusia (IPM)")
                    