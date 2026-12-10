#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:29
# Distributed under terms of the MIT license.

"""
Template source code tugas kelompok Analisis Big Data
"""

import streamlit as st
from utils import setup_page  

st.set_page_config (
    page_title="Kelompok 02",
    page_icon="📊",
    layout="wide"
)

setup_page() 
st.markdown("""
<style>

/* Background sidebar pink */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #F9A8D4,
        #EC4899,
        #BE185D
    );
}

/* Tulisan sidebar putih */
[data-testid="stSidebar"] * {
    color: white;
}

/* Menu yang sedang dipilih */
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background-color: #DB2777;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

st.title("Proyek Kelompok 02")
st.caption("Aplikasi streamlit kelompok 02")

pages = [
    st.Page("page1.py", title="Home", icon="🏠"),
    st.Page("page2.py", title="Data", icon="📊"),
    st.Page("page3.py", title="Visualisasi", icon="⚙️"),
    st.Page("page4.py", title="Profil kelompok", icon="👤")
]

pg = st.navigation (
    pages,
    position = 'sidebar',
    expanded = True
)

pg.run()
