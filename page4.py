import streamlit as st

st.title("👥 Profil")
st.caption("Kelompok 007 - ELA6105")

# TODO: ganti dengan data anggota kelompok yang sebenarnya
anggota = [
    {"nama": "Mecca El Shina", "nim": "021002405011", "peran": "Home"},
    {"nama": "Resti Fatih Isnaini Rahma", "nim": "021002405014", "peran": "Penghubung Ke Pa Anung"},
     {"nama": "Gia Zhulaika Amanah", "nim": "021002405015", "peran": "Visualisasi"},
    {"nama": "Hilma Zakiyatul Fakiroh", "nim": "021002405024", "peran": "Data"},
]

cols = st.columns(len(anggota))
for col, a in zip(cols, anggota):
    with col:
        with st.container(border=True):
            st.markdown("### 👤")
            st.subheader(a["nama"])
            st.write(f'NIM: {a["nim"]}')
            st.write(f'Peran: {a["peran"]}')

st.divider()
st.write("Dashboard ini dibuat untuk tugas kelompok mata kuliah Analisis Big Data.")