import os
import streamlit as st
from utils import hero

# HEADER
hero("👥 Anggota", "Kelompok 02 Chaubella")

# DATA ANGGOTA
anggota = [
    {
        "nama": "Mecca El Shina",
        "nim": "021002405011",
        "peran": "Home Page",
        "foto": "mecca.jpg.jpeg"
    },
    {
        "nama": "Resti Fatih Isnaini Rahma",
        "nim": "021002405014",
        "peran": "Profil Kelompok",
        "foto": "resti.jpg.jpeg"
    },
    {
        "nama": "Gia Zhulaika Amanah",
        "nim": "021002405015",
        "peran": "Data Visualization",
        "foto": "gia.jpg.jpeg"
    },
    {
        "nama": "Hilma Zakiyatul Fakiroh",
        "nim": "021002405024",
        "peran": "Data",
        "foto": "hilma.jpg.jpeg"
    }
]

# MOTTO
motto = "One Team, One Vision, One Impact."

# CUSTOM CSS
st.markdown("""
<style>
.stat-box {
    background: linear-gradient(135deg, #5945e8, #853bea);
    padding: 20px;
    border-radius: 15px;
    color: white;
    text-align: center;
}

.stat-number {
    font-size: 30px;
    font-weight: bold;
}

.stat-label {
    font-size: 14px;
}

.role {
    display: inline-block;
    background: #eee8ff;
    color: #7045d9;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

.motto {
    color: #7045d9;
    font-size: 12px;
    font-style: italic;
    font-weight: 600;
    text-align: center;
    margin-top: 12px;
}
</style>
""", unsafe_allow_html=True)


# STATISTIK KELOMPOK
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">04</div>
        <div class="stat-label">Total Anggota</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">02</div>
        <div class="stat-label">Nomor Kelompok</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">01</div>
        <div class="stat-label">Project</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")

# PROFIL ANGGOTA
st.subheader("👥 Our Team")
st.caption("Meet the people behind Chaubella!")

cols = st.columns(4)

for col, a in zip(cols, anggota):
    with col:
        with st.container(border=True):

            path = os.path.join("foto", a["foto"])

            if os.path.exists(path):
                st.image(path, use_container_width=True)
            else:
                st.markdown("### 👤")

            st.markdown(f"### {a['nama']}")

            st.caption(f"NIM: {a['nim']}")

            # PERAN
            st.markdown(
                f'<div class="role">{a["peran"]}</div>',
                unsafe_allow_html=True
            )

            # MOTTO
            st.markdown(
                f'<div class="motto">"{motto}"</div>',
                unsafe_allow_html=True
            )


# ABOUT GROUP
st.divider()

st.subheader("💜 About Chaubella")

st.markdown("""
Kelompok 02 Chaubella merupakan tim yang terdiri dari
empat mahasiswa yang berkolaborasi dalam mengembangkan
aplikasi berbasis Streamlit untuk memenuhi tugas
mata kuliah Analisis Big Data.

Setiap anggota memiliki tanggung jawab masing-masing,
mulai dari pengembangan halaman utama, pengelolaan data,
visualisasi data, hingga penyajian informasi kelompok.

Melalui kolaborasi ini, kami berupaya menghasilkan
aplikasi yang informatif, interaktif, dan mudah digunakan.
""")


# MOTTO BANNER
st.markdown("""
<div style="
    background: linear-gradient(135deg, #5945e8, #853bea);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-top: 15px;
">
    <h3 style="color:white;">
        One Team, One Vision, One Impact. ✨
    </h3>
    <p style="color:#eee;">
        Kelompok 02 Chaubella
    </p>
</div>
""", unsafe_allow_html=True)


# FOOTER
st.write("")
st.caption("© 2026 Kelompok 02 Chaubella | Analisis Big Data")


