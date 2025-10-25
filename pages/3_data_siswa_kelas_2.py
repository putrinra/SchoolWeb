import streamlit as st
import pandas as pd
from datetime import date
import calendar
import base64

# ------------------- Konfigurasi Halaman -------------------
st.set_page_config(page_title="Data Siswa Kelas 1", layout="wide")

# Tombol kembali ke dashboard
st.markdown(
    """
    <style>
    .back-btn {
        background-color: transparent;
        border: none;
        font-size: 16px;
        color: #2E5C2C;
        cursor: pointer;
    }
    </style>
    """,
    unsafe_allow_html=True
)

if st.button("←", key="back"):
    st.switch_page("1_dashboard.py")

st.title("Data Siswa Kelas 2")

# ------------------- Data Siswa -------------------
# Data contoh (bisa diganti CSV)
if "siswa" not in st.session_state:
    st.session_state.siswa = pd.DataFrame([
        {"ID": 1, "Nama": "Siswa 1", "Jenis Kelamin": "Laki-laki", "Kelas": "A"},
        {"ID": 2, "Nama": "Siswa 2", "Jenis Kelamin": "Perempuan", "Kelas": "A"},
    ])

df = st.session_state.siswa

# ------------------- Tampilan Tabel -------------------
st.markdown("### Daftar Siswa")

st.markdown(
    """
    <style>
    table {
        font-size: 15px;
    }
    .action-btn {
        border: none;
        background: none;
        cursor: pointer;
        font-size: 18px;
        margin-right: 5px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

for i, row in df.iterrows():
    col1, col2, col3, col4, col5 = st.columns([0.3, 2, 1.2, 0.5, 1])
    with col1:
        st.write(row["ID"])
    with col2:
        st.write(row["Nama"])
    with col3:
        st.write(row["Jenis Kelamin"])
    with col4:
        st.write(row["Kelas"])
    with col5:
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("🗒️", key=f"absen_{i}", help="Lihat Rekap Absen"):
                st.session_state.selected_siswa = row.to_dict()
                st.switch_page("pages/rekap_absen_2.py")
        with c2:
            if st.button("✏️", key=f"edit_{i}", help="Edit Data Siswa"):
                st.session_state.selected_siswa = row.to_dict()
                st.switch_page("pages/edit_data_2.py")
        with c3:
            if st.button("🗑️", key=f"hapus_{i}", help="Hapus Siswa"):
                st.session_state.siswa = df.drop(i).reset_index(drop=True)
                st.success(f"Data {row['Nama']} berhasil dihapus!")
                st.rerun()

st.divider()
st.write(f"**Jumlah Siswa:** {len(df)}")
