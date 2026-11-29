import os                                  
import streamlit as st
from utils import hero                    

hero("👥 Anggota", "Kelompok 007 Chaubella")

anggota = [
    {"nama": "Mecca El Shina", "nim": "021002405011", "foto": "mecca.jpg.jpeg"},
    {"nama": "Resti Fatih Isnaini Rahma", "nim": "021002405014", "foto": "resti.jpg.jpeg"},
    {"nama": "Gia Zhulaika Amanah", "nim": "021002405015", "foto": "gia.jpg.jpeg"},
    {"nama": "Hilma Zakiyatul Fakiroh", "nim": "021002405024", "peran": "Data", "foto": "hilma.jpg.jpeg"},
]

cols = st.columns(len(anggota))
for col, a in zip(cols, anggota):
    with col:
        with st.container(border=True):
            path = os.path.join("foto", a["foto"])      
            if os.path.exists(path):                   
                st.image(path, width=160)               
            else:
                st.markdown("### 👤")
            st.subheader(a["nama"])
            st.write(f'NIM: {a["nim"]}')
        

st.divider()
st.write("Dashboard ini dibuat untuk tugas kelompok mata kuliah Analisis Big Data.")