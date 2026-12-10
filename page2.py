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



import streamlit as st
import pandas as pd
from utils import hero, show_table


# =====================================
# MEMUAT DATA
# =====================================

@st.cache_data
def load_data():
    return pd.read_csv("data_tpt_ipm_2020_2024.csv")


df = load_data()

# Memastikan format data benar
df["Tahun"] = pd.to_numeric(df["Tahun"], errors="coerce")
df["TPT"] = pd.to_numeric(df["TPT"], errors="coerce")
df["IPM"] = pd.to_numeric(df["IPM"], errors="coerce")

df = df.dropna(subset=["Tahun", "TPT", "IPM", "Provinsi"])
df["Tahun"] = df["Tahun"].astype(int)


# =====================================
# HEADER
# =====================================

hero(
    "📊 Data TPT dan IPM Indonesia",
    "Data mentah dari BPS, bisa difilter berdasarkan provinsi dan tahun."
)


# =====================================
# FILTER DATA
# =====================================

st.subheader("🔎 Filter dan Pencarian Data")

col1, col2 = st.columns(2)

provinsi_list = sorted(df["Provinsi"].unique())

pilih_provinsi = col1.multiselect(
    "Pilih Provinsi",
    provinsi_list,
    default=[]
)

tahun_min = int(df["Tahun"].min())
tahun_max = int(df["Tahun"].max())

pilih_tahun = col2.slider(
    "Rentang Tahun",
    tahun_min,
    tahun_max,
    (tahun_min, tahun_max)
)

# Pencarian provinsi
cari = st.text_input(
    "🔍 Cari Nama Provinsi",
    placeholder="Masukkan nama provinsi..."
)

# =====================================
# PROSES FILTER
# =====================================

data = df[df["Tahun"].between(*pilih_tahun)].copy()

if pilih_provinsi:
    data = data[data["Provinsi"].isin(pilih_provinsi)]

if cari:
    data = data[
        data["Provinsi"].str.contains(
            cari,
            case=False,
            na=False
        )
    ]


# =====================================
# RINGKASAN STATISTIK
# =====================================

st.subheader("📌 Ringkasan Statistik")

if data.empty:

    st.warning("Data tidak ditemukan. Silakan ubah filter pencarian.")

else:

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Jumlah Baris",
        len(data)
    )

    m2.metric(
        "Rata-rata TPT",
        f'{data["TPT"].mean():.2f}%'
    )

    m3.metric(
        "Rata-rata IPM",
        f'{data["IPM"].mean():.2f}'
    )


    # =====================================
    # STATISTIK TERTINGGI DAN TERENDAH
    # =====================================

    st.subheader("🏆 Statistik Tertinggi dan Terendah")

    a, b, c, d = st.columns(4)

    max_tpt = data.loc[data["TPT"].idxmax()]
    min_tpt = data.loc[data["TPT"].idxmin()]

    max_ipm = data.loc[data["IPM"].idxmax()]
    min_ipm = data.loc[data["IPM"].idxmin()]

    a.metric(
        "TPT Tertinggi",
        f'{max_tpt["TPT"]:.2f}%',
        f'{max_tpt["Provinsi"]} ({max_tpt["Tahun"]})'
    )

    b.metric(
        "TPT Terendah",
        f'{min_tpt["TPT"]:.2f}%',
        f'{min_tpt["Provinsi"]} ({min_tpt["Tahun"]})'
    )

    c.metric(
        "IPM Tertinggi",
        f'{max_ipm["IPM"]:.2f}',
        f'{max_ipm["Provinsi"]} ({max_ipm["Tahun"]})'
    )

    d.metric(
        "IPM Terendah",
        f'{min_ipm["IPM"]:.2f}',
        f'{min_ipm["Provinsi"]} ({min_ipm["Tahun"]})'
    )


    # =====================================
    # KATEGORI IPM
    # =====================================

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

    data_tabel["Kategori IPM"] = (
        data_tabel["IPM"].apply(kategori_ipm)
    )


    # =====================================
    # TABEL DATA
    # =====================================

    st.subheader("📋 Tabel Data TPT dan IPM")

    show_table(
        data_tabel,
        hide_index=True
    )

    st.caption(
        f"Menampilkan {len(data_tabel)} baris data."
    )


    # =====================================
    # DOWNLOAD CSV
    # =====================================

    st.subheader("📥 Unduh Dataset")

    st.download_button(
        label="📥 Download Data (CSV)",
        data=data_tabel.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name="data_tpt_ipm_filter.csv",
        mime="text/csv",
        use_container_width=True
    )


    # =====================================
    # STATISTIK DESKRIPTIF
    # =====================================

    with st.expander("📊 Statistik Deskriptif"):

        st.write(
            data[["TPT", "IPM"]].describe()
        )


# =====================================
# INFORMASI DATASET
# =====================================

with st.expander("ℹ️ Informasi Dataset"):

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Jumlah Provinsi",
        df["Provinsi"].nunique()
    )

    col2.metric(
        "Periode Awal",
        df["Tahun"].min()
    )

    col3.metric(
        "Periode Akhir",
        df["Tahun"].max()
    )

    st.write("**Sumber Data:** Badan Pusat Statistik (BPS)")

    st.write("**Variabel Penelitian:**")

    st.write("- Tingkat Pengangguran Terbuka (TPT)")
    st.write("- Indeks Pembangunan Manusia (IPM)")

    st.write(
        "**Periode Pengamatan:** "
        f"{df['Tahun'].min()}–{df['Tahun'].max()}"
    )

                    