
import streamlit as st
import pandas as pd
<<<<<<< HEAD
from utils import hero, show_table
=======
<<<<<<< HEAD
import os

st.set_page_config(
    layout="wide",
    page_title="Dashboard Data Ekonomi Indonesia"
)

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "bigdata_kelompok.csv")

@simulasi-kelas-BSW/
def load_data(page.py):
    return pd.read_csv(simulasi-kelas-BSW)
=======
from utils import hero, show_table 
>>>>>>> f0b63c517286eecaa9b8ea66b98fee251b67ab54


# ==============================
# LOAD DATA
# ==============================

@st.cache_data
def load_data():
    return pd.read_csv("data_tpt_ipm_2020_2024.csv")

>>>>>>> b97207804bbf799ccf9a154a2ac9d5eabad40fb3

df = load_data()


# ==============================
# HEADER
# ==============================

hero(
    "📊 Data TPT dan IPM Indonesia",
    "Data mentah dari BPS, bisa difilter berdasarkan provinsi dan tahun."
)


# ==============================
# FILTER DATA
# ==============================

col1, col2 = st.columns(2)

provinsi_list = sorted(df["Provinsi"].dropna().unique())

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


# ==============================
# PENCARIAN PROVINSI
# ==============================

cari = st.text_input(
    "🔍 Cari Provinsi",
    placeholder="Masukkan nama provinsi..."
)


# ==============================
# FILTER DATAFRAME
# ==============================

data = df[df["Tahun"].between(*pilih_tahun)]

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


# ==============================
# RINGKASAN DATA
# ==============================

st.subheader("📈 Ringkasan Data")

m1, m2, m3 = st.columns(3)

m1.metric("Jumlah Baris", len(data))

if not data.empty:
    m2.metric(
        "Rata-rata TPT",
        f'{data["TPT"].mean():.2f}%'
    )

    m3.metric(
        "Rata-rata IPM",
        f'{data["IPM"].mean():.2f}'
    )
else:
    m2.metric("Rata-rata TPT", "-")
    m3.metric("Rata-rata IPM", "-")


# ==============================
# STATISTIK TERTINGGI DAN TERENDAH
# ==============================

st.subheader("🏆 Statistik Tertinggi dan Terendah")

a, b, c, d = st.columns(4)

if not data.empty:

    max_tpt = data.loc[data["TPT"].idxmax()]
    min_tpt = data.loc[data["TPT"].idxmin()]

    max_ipm = data.loc[data["IPM"].idxmax()]
    min_ipm = data.loc[data["IPM"].idxmin()]

    a.metric(
        "TPT Tertinggi",
        f'{max_tpt["TPT"]:.2f}%',
        max_tpt["Provinsi"]
    )

    b.metric(
        "TPT Terendah",
        f'{min_tpt["TPT"]:.2f}%',
        min_tpt["Provinsi"]
    )

    c.metric(
        "IPM Tertinggi",
        f'{max_ipm["IPM"]:.2f}',
        max_ipm["Provinsi"]
    )

    d.metric(
        "IPM Terendah",
        f'{min_ipm["IPM"]:.2f}',
        min_ipm["Provinsi"]
    )

else:
    st.warning("Data tidak ditemukan.")


# ==============================
# TABEL DATA
# ==============================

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

data_tabel["Kategori IPM"] = data_tabel["IPM"].apply(
    kategori_ipm
)

show_table(data_tabel, hide_index=True)


# ==============================
# DOWNLOAD DATA
# ==============================

st.download_button(
    label="📥 Download Data (CSV)",
    data=data_tabel.to_csv(
        index=False
    ).encode("utf-8-sig"),
    file_name="data_tpt_ipm_filter.csv",
    mime="text/csv",
    use_container_width=True
)


# ==============================
# STATISTIK DESKRIPTIF
# ==============================

with st.expander("📊 Statistik Deskriptif"):

    if not data.empty:
        st.write(
            data[["TPT", "IPM"]].describe()
        )
    else:
        st.info("Tidak ada data untuk ditampilkan.")


# ==============================
# INFORMASI DATASET
# ==============================

with st.expander("ℹ️ Informasi Dataset"):

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Jumlah Provinsi",
        df["Provinsi"].nunique()
    )

    col2.metric(
        "Periode Awal",
        int(df["Tahun"].min())
    )

    col3.metric(
        "Periode Akhir",
        int(df["Tahun"].max())
    )

    st.write("**Sumber Data:** Badan Pusat Statistik (BPS)")

    st.write("**Variabel:**")
    st.write("- Tingkat Pengangguran Terbuka (TPT)")
    st.write("- Indeks Pembangunan Manusia (IPM)")
