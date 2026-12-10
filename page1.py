#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:33
# Distributed under terms of the MIT license.

"""

"""
import streamlit as st
import pandas as pd
import plotly.express as px

# Mengambil data
df = pd.read_csv("data_tpt_ipm_2020_2024.csv")

st.set_page_config(
    page_title="Page 1",
    layout="wide",
)

st.title("Annyeonghaseyo, kelompok 2 imnida, kita akan memperlihatkan data Perkembangan TPT dan IPM Indonesia")
st.caption("Chaubella")


st.markdown("---")

st.header("📚 LANDASAN TEORI")
st.write("""
Landasan teori ini digunakan sebagai dasar dalam
menganalisis Tingkat Pengangguran Terbuka (TPT)
dan Indeks Pembangunan Manusia (IPM) di Indonesia.
""")

# 1. Pengangguran
st.subheader("1. Pengertian Pengangguran")
st.write("""
Pengangguran merupakan penduduk usia kerja yang
belum memiliki pekerjaan dan termasuk dalam kategori
pengangguran berdasarkan konsep ketenagakerjaan BPS.
""")

st.markdown("""
**Sumber:**
[Badan Pusat Statistik - Konsep dan Definisi Ketenagakerjaan](https://web-api.bps.go.id/download.php?f=WOG1lCK6KEfjf7kkMjRirzVNVFZhNHFxRk1wT1EzdEFkNDdqc0RQUURiSHlWN05vU2QvZ3RHUGNPT2JPTXZoenp6MC9iZkFjdHlWdmRlVEFtSW00UWdxZEx2S1VDSi9tY3VBeTdkTFV3c3YvcTdtKzdxUXlaRVVYd0ZrRkpjT0I1cDEzK1UwYkIxd2NnR2lGUVNOOU1SQTNTbmkwZHhHT3F4NHA1eEE0dVRoVTgweEJUelFoOFhvRGppbVlEZG9tcGpaelRmMVIyYkthYVhWZVpYY1RKbUhHSklYTzV4NElVUElVWmNuYTE3OGpmVVNVQWQ4L2pHODJzeXUvUVVuR2s5SWhYU24yQUlTeFl3N3U0SUdvMjVFdWZoWkpPZys4R05UMmdRPT0%3D)
""")

# 2. TPT
st.subheader("2. Tingkat Pengangguran Terbuka (TPT)")
st.write("""
Tingkat Pengangguran Terbuka (TPT) merupakan
persentase jumlah pengangguran terhadap jumlah
angkatan kerja.
""")

st.latex(r"TPT = \frac{Jumlah\ Pengangguran}{Jumlah\ Angkatan\ Kerja} \times 100\%")

st.markdown("""
**Sumber:**
[BPS - Metadata Indikator Tingkat Pengangguran Terbuka](https://sirusa.bps.go.id/metadata/indikator/a01e3c6e-4ff4-b123-802d-0fd123354d1b)
""")

# 3. IPM
st.subheader("3. Indeks Pembangunan Manusia (IPM)")
st.write("""
Indeks Pembangunan Manusia (IPM) merupakan indikator
yang digunakan untuk mengukur kualitas pembangunan
manusia melalui tiga dimensi dasar:
""")

st.markdown("""
- **Kesehatan:** Umur Harapan Hidup.
- **Pendidikan:** Harapan Lama Sekolah dan Rata-rata Lama Sekolah.
- **Standar Hidup Layak:** Pengeluaran Riil Per Kapita yang Disesuaikan.
""")

st.markdown("""
**Sumber:**
[BPS - Metadata Indikator Indeks Pembangunan Manusia](https://sirusa.web.bps.go.id/sirusa/indikator/5f03eaac-a8b7-dc6e-4b73-26999b26af8f)
""")

# 4. Hubungan TPT dan IPM
st.subheader("4. Hubungan TPT dan IPM")
st.write("""
Analisis hubungan TPT dan IPM dilakukan untuk
mengetahui keterkaitan antara kondisi ketenagakerjaan
dengan tingkat pembangunan manusia di berbagai
provinsi di Indonesia.

Analisis ini bertujuan melihat pola hubungan kedua
indikator, bukan langsung menyimpulkan hubungan sebab-akibat.
""")

# 5. Tujuan Analisis
st.subheader("5. Tujuan Analisis")
st.markdown("""
1. Mengetahui kondisi pengangguran di Indonesia.
2. Membandingkan tingkat pengangguran antarprovinsi.
3. Mengetahui kondisi pembangunan manusia di Indonesia.
4. Menganalisis hubungan TPT dengan IPM antarprovinsi.
""")

# Daftar pustaka
st.markdown("---")
st.header("📖 Daftar Pustaka")

st.markdown("""
1. Badan Pusat Statistik. Konsep dan Definisi Ketenagakerjaan.
2. Badan Pusat Statistik. Metadata Indikator Tingkat Pengangguran Terbuka.
3. Badan Pusat Statistik. Metadata Indikator Indeks Pembangunan Manusia.
""")


# Mengaambil data nasional
nasional = df[df["Provinsi"].str.upper() == "INDONESIA"].copy()
nasional = nasional.sort_values("Tahun")

if not nasional.empty:
    terbaru = nasional[nasional["Tahun"] == 2024].iloc[0]

    st.subheader("Indikator Nasional Tahun 2024")

    col1, col2 = st.columns(2)

    col1.metric(
        "Tingkat Pengangguran Terbuka",
        f'{terbaru["TPT"]:2F}%'
)
            
    col2.metric("indeks pembangunan manusia",
              f'{terbaru["IPM"]:.2F}'
)

st.divider()

st.subheader("Perkembangan Indikator Nasional")

pilihan = st.selectbox(
    "Pilih Indikator",
    ["TPT", "IPM"]
)

fig = px.line(
    nasional,
    x="Tahun",
    y=pilihan,
    markers=True,
    title=f"Perkembangan {pilihan} Indonesia 2020-2024"
)

st.plotly_chart(fig, use_container_width=True)


st.divider()

st.subheader("Tentang Dashboard")

st.write("""Dashboard ini dibuat untuk melihat perkembangan kondisi ketenagakerjaan dan pembangunan manusia di Indonesia. Pengguna dapat melihat data nasional, membandingkan antarprovinsi, serta mengamati perubahan kedua indikator dari tahun 2020 sampai 2024.""")

st.info(
    "Sumber data: Badan Pusat Statistik (BPS)."
    "Data TPT menggunakan periode Agustus."
)
st.markdown("---")

