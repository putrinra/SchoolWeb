import streamlit as st
import pandas as pd
import calendar
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

st.set_page_config(page_title="Rekap Absen", layout="wide")

if "selected_siswa" not in st.session_state:
    st.warning("Tidak ada data siswa yang dipilih.")
    st.stop()

siswa = st.session_state.selected_siswa
st.title(f"Rekap Absen - {siswa['Nama']}")

bulan = st.selectbox("Pilih Bulan", range(1, 13), format_func=lambda x: calendar.month_name[x])
tahun = datetime.now().year
hari_dalam_bulan = calendar.monthrange(tahun, bulan)[1]

# Buat data absensi simulasi
absensi = pd.DataFrame({
    "Tanggal": [f"{tahun}-{bulan:02d}-{i+1:02d}" for i in range(hari_dalam_bulan)],
    "Status": ["Hadir" if i % 6 != 0 else "Izin" for i in range(hari_dalam_bulan)]
})

st.dataframe(absensi, use_container_width=True)

# ------------------- Konversi ke PDF -------------------
def buat_pdf(data, nama, bulan, tahun):
    nama_file = f"Rekap_Absen_{nama}_{bulan}_{tahun}.pdf"
    doc = SimpleDocTemplate(nama_file, pagesize=A4)
    styles = getSampleStyleSheet()
    elemen = []

    elemen.append(Paragraph(f"<b>Rekap Absensi Siswa</b>", styles["Title"]))
    elemen.append(Paragraph(f"Nama: {nama}", styles["Normal"]))
    elemen.append(Paragraph(f"Bulan: {calendar.month_name[bulan]} {tahun}", styles["Normal"]))
    elemen.append(Spacer(1, 12))

    table_data = [["Tanggal", "Status"]] + data.values.tolist()
    t = Table(table_data)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#C6E6C3")),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    elemen.append(t)
    doc.build(elemen)
    return nama_file

if st.button("📄 Unduh sebagai PDF"):
    pdf_file = buat_pdf(absensi, siswa["Nama"], bulan, tahun)
    with open(pdf_file, "rb") as f:
        st.download_button("⬇️ Klik untuk mengunduh PDF", f, file_name=pdf_file, mime="application/pdf")

if st.button("⬅️ Kembali"):
    st.switch_page("pages/data_siswa_kelas1.py")
