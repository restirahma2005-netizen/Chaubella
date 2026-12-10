"""Fungsi bantu yang dipakai semua halaman (data, tampilan, grafik)."""
from pathlib import Path

import pandas as pd
import streamlit as st

CSV_FILE = Path(__file__).parent / "data_tpt_ipm_2020_2024.csv"
PALETTE = ["#4F46E5", "#06B6D4", "#F59E0B", "#EC4899", "#10B981", "#8B5CF6"]

CSS = """
<style>
.block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 1200px;}
[data-testid="stSidebar"] {background: linear-gradient(180deg, #312E81 0%, #4F46E5 100%);}
[data-testid="stSidebar"] * {color: #FFFFFF !important;}
[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 16px;
    padding: 16px 20px; box-shadow: 0 1px 3px rgba(15,23,42,.06);
}
.hero {
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
    padding: 2rem 2.2rem; border-radius: 20px; margin-bottom: 1.5rem;
    box-shadow: 0 8px 24px rgba(79,70,229,.25);
}
.hero-title {color: #FFFFFF; font-size: 2rem; font-weight: 700; line-height: 1.25;}
.hero-sub {color: #E0E7FF; margin-top: .5rem; font-size: 1.02rem;}
.member-card {
    background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 18px;
    padding: 1.6rem 1rem; text-align: center; box-shadow: 0 2px 8px rgba(15,23,42,.06);
}
.avatar {
    width: 84px; height: 84px; border-radius: 50%; margin: 0 auto 1rem auto;
    background: linear-gradient(135deg, #4F46E5, #EC4899); color: #FFFFFF;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.9rem; font-weight: 700; overflow: hidden;
}
.avatar img {width: 100%; height: 100%; object-fit: cover;}
.member-name {font-weight: 700; font-size: 1.1rem; color: #0F172A;}
.member-meta {color: #64748B; font-size: .92rem; margin-top: .2rem;}
.badge {
    display: inline-block; margin-top: .8rem; padding: .2rem .8rem; border-radius: 999px;
    background: #EEF2FF; color: #4F46E5; font-size: .82rem; font-weight: 600;
}
</style>
"""


def setup_page():
    """Pasang CSS. Dipanggil sekali di app.py."""
    st.markdown(CSS, unsafe_allow_html=True)


@st.cache_data
def load_data():
    df = pd.read_csv(CSV_FILE)
    df.columns = df.columns.str.strip()
    df["Provinsi"] = df["Provinsi"].astype(str).str.strip()
    return df


def hero(title, subtitle=""):
    """Banner judul di bagian atas tiap halaman."""
    st.markdown(
        f'<div class="hero"><div class="hero-title">{title}</div>'
        f'<div class="hero-sub">{subtitle}</div></div>',
        unsafe_allow_html=True,
    )


def style_fig(fig, height=420):
    """Samakan tampilan semua grafik plotly."""
    fig.update_layout(
        template="plotly_white",
        height=height,
        colorway=PALETTE,
        margin=dict(l=10, r=10, t=60, b=10),
        font=dict(size=13),
        title=dict(font=dict(size=18)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def show_plot(fig):
    """Tampilkan grafik; aman untuk versi Streamlit lama maupun baru."""
    try:
        st.plotly_chart(fig, use_container_width=True)
    except TypeError:
        st.plotly_chart(fig, width="stretch")


def show_table(data, **kwargs):
    """Tampilkan tabel; aman untuk versi Streamlit lama maupun baru."""
    try:
        st.dataframe(data, use_container_width=True, **kwargs)
    except TypeError:
        st.dataframe(data, width="stretch", **kwargs)
