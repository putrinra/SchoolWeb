import streamlit as st
import pandas as pd
from datetime import datetime, date
import calendar
import base64

# Konfigurasi halaman
st.set_page_config(page_title="Data Siswa Kelas 1 - MI Roudlotul Ihsan", layout="wide")

# Inisialisasi session state untuk data siswa kelas 1
if 'students_kelas_1' not in st.session_state:
    st.session_state.students_kelas_1 = [
        {
            'id': 1,
            'nama_lengkap': 'Ahmad Fauzi',
            'nik': '3578012345678901',
            'nisn': '0012345678',
            'alamat': 'Jl. Merdeka No. 10, Surabaya',
            'nama_ibu': 'Siti Aminah',
            'nama_ayah': 'Budi Santoso',
            'alamat_ortu': 'Jl. Merdeka No. 10, Surabaya',
            'kartu_keluarga': '3578012345678900',
            'akta_kelahiran': 'AK/2010/001',
            'jenis_kelamin': 'Siswa',
            'kelas': '1',
            'absensi': {}
        }
    ]

# Inisialisasi state untuk bulan dan tahun
if 'selected_month' not in st.session_state:
    st.session_state.selected_month = datetime.now().month

if 'selected_year' not in st.session_state:
    st.session_state.selected_year = datetime.now().year

# Inisialisasi state untuk tampilan detail
if 'show_notes' not in st.session_state:
    st.session_state.show_notes = None

if 'edit_student' not in st.session_state:
    st.session_state.edit_student = None

if 'selected_month' not in st.session_state:
    st.session_state.selected_month = datetime.now().month

if 'selected_year' not in st.session_state:
    st.session_state.selected_year = datetime.now().year

if 'show_detail' not in st.session_state:
    st.session_state.show_detail = None

if 'show_notes' not in st.session_state:
    st.session_state.show_notes = None

if 'edit_student' not in st.session_state:
    st.session_state.edit_student = None

# CSS Custom - Mirip dengan desain yang diberikan
st.markdown("""
    <style>
    [data-testid="stSidebar"] {display: none;}
    
    /* Styling untuk tombol */
    div[data-testid="stButton"] > button {
        border-radius: 8px;
        font-weight: 300;
        transition: all 0.2s ease;
    }

    /* Tombol Kembali (←) - target by title (help text) */
    div[data-testid="stButton"] > button[title="Kembali ke Dashboard"] {
        background-color: transparent !important;
        color: #4a7c59 !important;
        border: 1px solid #4a7c59 !important;
        padding: 0.3px 0.6px !important;
        font-size: 14px !important;
        min-width: 36px !important;
        height: 36px !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
    }

    /* Tombol Tambah (➕) - target by title (help text) */
    div[data-testid="stButton"] > button[title="Tambah Siswa"] {
        background: linear-gradient(135deg, #4a7c59 0%, #5a8c69 100%) !important;
        color: white !important;
        border: none !important;
        padding: 6px 10px !important;
        font-size: 14px !important;
        min-width: 36px !important;
        height: 44px !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
    }

    /* Tombol Aksi dalam tabel */
    .action-buttons {
        display: flex;
        gap: 8px;
        justify-content: center;
    }

    .action-button {
        background: none;
        border: none;
        font-size: 20px;
        cursor: pointer;
        padding: 5px;
        border-radius: 4px;
        transition: all 0.2s ease;
    }

    .view-button { color: #2196F3; }
    .edit-button { color: #4CAF50; }
    .delete-button { color: #F44336; }

    .action-button:hover {
        transform: translateY(-2px);
    }

    /* Small action buttons (override global button styles) */
    div[data-testid="stButton"] > button[title="Lihat Rekap"],
    div[data-testid="stButton"] > button[title="Edit Data"],
    div[data-testid="stButton"] > button[title="Hapus"] {
        padding: 6px 8px !important;
        font-size: 14px !important;
        min-width: 36px !important;
        width: auto !important;
        box-shadow: none !important;
        height: 44px !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
    }

    /* Header tabel */
    .table-header {
        background-color: #4a7c59 !important;
        color: white !important;
        padding: 12px 8px !important;
        text-align: center;
        font-weight: 500;
        border-radius: 4px;
    }

    /* Container tabel */
    .table-container {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 20px 0;
    }

    /* Styling untuk input dan select */
    div[data-baseweb="input"] {
        border-radius: 8px;
    }

    div[data-baseweb="select"] {
        border-radius: 8px;
    }

    /* Styling untuk checkbox */
    [data-testid="stCheckbox"] {
        display: flex;
        justify-content: center;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
    /* Reset dan base styles */
    .stApp {
        background-color: #f5f5f5;
    }
    
    /* Header hijau di atas */
    .top-header {
        background: linear-gradient(90deg, #4a7c59 0%, #5a8c69 100%);
        padding: 1rem 2rem;
        margin: -6rem -6rem 2rem -6rem;
        color: white;
    }
    
    /* Container utama dengan background putih */
    .main-container {
        background: white;
        padding: 2rem;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 2rem auto;
        max-width: 1200px;
    }
    
    /* Logo dan header dashboard */
    .dashboard-header {
        text-align: left;
        margin-bottom: 2rem;
    }
    
    .logo-container {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1rem;
    }
    
    .welcome-text {
        color: #4a7c59;
        font-size: 1.2rem;
        font-weight: 600;
        text-align: right;
        margin-bottom: 1rem;
    }
    
    .dashboard-title {
        color: #4a7c59;
        font-size: 2rem;
        font-weight: 700;
        margin: 1rem 0;
    }
    
    .dashboard-subtitle {
        color: #666;
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    
    /* Tombol kelas - style baru */
    .class-button-container {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1rem;
        margin: 2rem 0;
    }
    
    /* Global button styles for large navigation buttons — exclude small action/back/add buttons */
    div[data-testid="stButton"] button:not([title="Kembali ke Dashboard"]):not([title="Tambah Siswa"]):not([title="Lihat Rekap"]):not([title="Edit Data"]):not([title="Hapus"]) {
        background: linear-gradient(135deg, #4a7c59 0%, #5a8c69 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 1.5rem 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 8px rgba(74, 124, 89, 0.3) !important;
    }
    
    div[data-testid="stButton"] button:not([title="Kembali ke Dashboard"]):not([title="Tambah Siswa"]):not([title="Lihat Rekap"]):not([title="Edit Data"]):not([title="Hapus"]) :hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 6px 12px rgba(74, 124, 89, 0.4) !important;
    }
    
    /* Search box */
    .search-container {
        margin: 1.5rem 0;
    }
    
    div[data-baseweb="input"] {
        background-color: #f0f4f0 !important;
        border-radius: 8px !important;
    }
    
    /* Select box untuk tahun */
    div[data-baseweb="select"] {
        background-color: #f0f4f0 !important;
        border-radius: 8px !important;
    }
    
    /* Header tabel */
    .table-header {
        background-color: #d4edda !important;
        padding: 0.8rem;
        border-radius: 6px;
        font-weight: 600;
        color: #155724;
        text-align: center;
    }
    
    /* Checkbox styling */
    div[data-testid="stCheckbox"] {
        display: flex;
        justify-content: center;
    }
    
    /* Action buttons di tabel */
    .action-buttons button {
        padding: 0.3rem 0.6rem !important;
        font-size: 1.2rem !important;
        min-width: 35px !important;
    }
    
    /* Card untuk halaman data siswa */
    .data-card {
        background: white;
        padding: 1.5rem;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    /* Back button */
    .back-button button {
        background: transparent !important;
        color: #4a7c59 !important;
        border: 2px solid #4a7c59 !important;
        padding: 0.5rem 1rem !important;
        font-size: 1.5rem !important;
    }
    
    /* Info box */
    .info-box {
        background: #e8f5e9;
        border-left: 4px solid #4a7c59;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    
    /* Hilangkan padding default streamlit */
    .block-container {
        padding-top: 2rem !important;
    }
    
    /* Style untuk form */
    .stTextInput input, .stTextArea textarea {
        border-radius: 6px !important;
        border: 1px solid #ddd !important;
    }
    
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #4a7c59 !important;
        box-shadow: 0 0 0 2px rgba(74, 124, 89, 0.1) !important;
    }
    
    /* Legends */
    .legend-container {
        display: flex;
        gap: 1rem;
        justify-content: center;
        margin: 2rem 0;
    }
    
    .legend-item {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 1rem;
        background: white;
        border-radius: 6px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .legend-dot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
    }
    
    .legend-hadir { background: #4ade80; }
    .legend-izin { background: #60a5fa; }
    .legend-alpha { background: #f87171; }
</style>
""", unsafe_allow_html=True)

def get_days_in_month(year, month):
    """Mendapatkan jumlah hari dalam bulan"""
    return calendar.monthrange(year, month)[1]

def get_month_name(month):
    """Mendapatkan nama bulan dalam bahasa Indonesia"""
    months = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni',
              'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
    return months[month - 1]

def halaman_dashboard():
    # Welcome text di kanan atas
    st.markdown('<div class="welcome-text">Selamat datang, admin!</div>', unsafe_allow_html=True)
    
    # Header dengan logo (simulasi)
    st.markdown("""
    <div class="dashboard-header">
        <div class="logo-container">
            <div style="width: 80px; height: 80px; background: linear-gradient(135deg, #4a7c59 0%, #6b9c7a 100%); 
                        border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-size: 2rem;">
                🕌
            </div>
        </div>
        <h1 class="dashboard-title">Dashboard MI Roudlotul Ihsan</h1>
        <p class="dashboard-subtitle">Pilih menu di bawah ini untuk mengelola data sekolah</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Search dan Tahun Pelajaran
    col1, col2 = st.columns([3, 1])
    with col1:
        search = st.text_input("", placeholder="Cari data...", label_visibility="collapsed", key="search_dashboard")
    with col2:
        tahun_pelajaran = st.selectbox("", ["2023/2024", "2024/2025", "2025/2026"], label_visibility="collapsed")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Tombol-tombol menu (2 kolom)
    col1, col2 = st.columns(2)
    
    menu_items = [
        ("Data Siswa Kelas 1", "1"),
        ("Data Siswa Kelas 4", "4"),
        ("Data Siswa Kelas 2", "2"),
        ("Data Siswa Kelas 5", "5"),
        ("Data Siswa Kelas 3", "3"),
        ("Data Siswa Kelas 6", "6"),
        ("Data Guru", "guru"),
        ("Data Pegawai", "pegawai")
    ]
    
    for idx, (label, kelas) in enumerate(menu_items):
        with col1 if idx % 2 == 0 else col2:
            if st.button(label, key=f"menu_{kelas}", use_container_width=True):
                if kelas not in ["guru", "pegawai"]:
                    st.session_state.selected_class = kelas
                    st.session_state.current_page = 'data_siswa'
                    st.rerun()
                else:
                    st.info(f"Fitur {label} dalam pengembangan")

def halaman_data_siswa(students):
    # Dapatkan jumlah hari dalam bulan yang dipilih
    days_in_month = get_days_in_month(st.session_state.selected_year, st.session_state.selected_month)
    
    # Filter berdasarkan pencarian
    if search:
        students = [s for s in students if search.lower() in s['nama_lengkap'].lower()]
    
    # Dapatkan jumlah hari dalam bulan yang dipilih
    days_in_month = get_days_in_month(st.session_state.selected_year, st.session_state.selected_month)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Info bulan yang dipilih
    st.markdown(f"### 📅 {get_month_name(st.session_state.selected_month)} {st.session_state.selected_year}")
    
    # Container untuk tabel (make horizontally scrollable, set min-width according to days)
    min_width = 500 + days_in_month * 40  # approximate width: base + per-day
    st.markdown(f"""
    <style>
    .table-container {{ overflow-x: auto; }}
    .table-inner {{ min-width: {min_width}px; display: inline-block; }}
    </style>
    <div class="table-container"><div class="table-inner">
    """, unsafe_allow_html=True)
    
    # Header tabel dengan tanggal
    header_cols = ["No", "Nama Siswa", "Jenis Kelamin", "Kelas"] + [str(i) for i in range(1, days_in_month + 1)] + ["Aksi"]
    num_cols = len(header_cols)
    
    # Buat kolom untuk header
    cols = st.columns([0.5, 2, 1.5, 0.8] + [0.5] * days_in_month + [1.5])
    
    # Tampilkan header
    for col, header in zip(cols, header_cols):
        col.markdown(f'<div class="table-header">{header}</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Data siswa
    for idx, student in enumerate(students, 1):
        # Inisialisasi absensi bulan ini jika belum ada
        month_key = f"{st.session_state.selected_year}-{st.session_state.selected_month:02d}"
        if month_key not in student['absensi']:
            student['absensi'][month_key] = {}
        
        cols = st.columns([0.5, 2, 1.5, 0.8] + [0.5] * days_in_month + [1.5])
        
        cols[0].write(str(idx))
        cols[1].write(student['nama_lengkap'])
        cols[2].write(student['jenis_kelamin'])
        cols[3].write(student['kelas'])
        
        # Checkbox untuk setiap hari dalam bulan
        for day in range(1, days_in_month + 1):
            day_key = f"{day:02d}"
            
            # Inisialisasi status absensi jika belum ada
            if day_key not in student['absensi'][month_key]:
                student['absensi'][month_key][day_key] = 'alpha'
            
            with cols[3 + day]:
                checkbox_key = f"check_{student['id']}_{month_key}_{day_key}"
                
                current_status = student['absensi'][month_key][day_key]
                
                if st.checkbox("", 
                             value=(current_status == 'hadir'),
                             key=checkbox_key,
                             label_visibility="collapsed"):
                    student['absensi'][month_key][day_key] = 'hadir'
                else:
                    student['absensi'][month_key][day_key] = 'alpha'
        
        # Action buttons (native Streamlit buttons placed inline to avoid stacking)
        with cols[3 + days_in_month + 1]:
            action_cols = st.columns([0.8, 0.8, 0.8])
            with action_cols[0]:
                if st.button("📋", key=f"notes_{student['id']}", help="Lihat Rekap", use_container_width=False):
                    st.session_state.show_notes = student['id']
                    st.rerun()
            with action_cols[1]:
                if st.button("✏️", key=f"edit_{student['id']}", help="Edit Data", use_container_width=False):
                    st.session_state.edit_student = student['id']
                    st.rerun()
            with action_cols[2]:
                if st.button("🗑️", key=f"delete_{student['id']}", help="Hapus", use_container_width=False):
                    st.session_state.students_kelas_1 = [s for s in st.session_state.students_kelas_1 if s['id'] != student['id']]
                    st.success(f"Siswa {student['nama_lengkap']} berhasil dihapus!")
                    st.rerun()
    
    # Tutup container tabel
    st.markdown('</div></div>', unsafe_allow_html=True)
    
    # Info Wali Kelas dan Jumlah Siswa
    st.markdown('<div class="table-container">', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.text_input("Wali Kelas", value="", key="wali_kelas", placeholder="Masukkan nama wali kelas")
    with col2:
        st.text_input("Jumlah Siswa", value=str(len(students)), key="jumlah_siswa", disabled=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Legend
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="legend-container">
        <div class="legend-item">
            <div class="legend-dot legend-hadir"></div>
            <span>Hadir</span>
        </div>
        <div class="legend-item">
            <div class="legend-dot legend-izin"></div>
            <span>Izin</span>
        </div>
        <div class="legend-item">
            <div class="legend-dot legend-alpha"></div>
            <span>Alpha</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def halaman_rekap_absensi():
    student = next((s for s in st.session_state.students_kelas_1 if s['id'] == st.session_state.show_notes), None)
    
    if not student:
        st.session_state.show_notes = None
        st.rerun()
        return
    
    col1, col2 = st.columns([1, 11])
    with col1:
        if st.button("←", key="back_notes"):
            st.session_state.show_notes = None
            st.rerun()
    
    st.markdown(f"""
    <div class="dashboard-header">
        <h1 class="dashboard-title">Rekap Absensi - {student["nama_lengkap"]}</h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Tampilkan rekap absensi per bulan
    if student['absensi']:
        for month_key in sorted(student['absensi'].keys(), reverse=True):
            year, month = map(int, month_key.split('-'))
            days_data = student['absensi'][month_key]
            
            hadir = sum(1 for status in days_data.values() if status == 'hadir')
            izin = sum(1 for status in days_data.values() if status == 'izin')
            alpha = sum(1 for status in days_data.values() if status == 'alpha')
            total_days = len(days_data)
            
            with st.expander(f"📅 {get_month_name(month)} {year}", expanded=False):
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Hadir", f"{hadir} hari")
                col2.metric("Izin", f"{izin} hari")
                col3.metric("Alpha", f"{alpha} hari")
                col4.metric("Total", f"{total_days} hari")
                
                # Detail per tanggal
                st.markdown("**Detail Kehadiran:**")
                cols_per_row = 10
                days = sorted([int(d) for d in days_data.keys()])
                
                for i in range(0, len(days), cols_per_row):
                    cols = st.columns(cols_per_row)
                    for j, day in enumerate(days[i:i+cols_per_row]):
                        day_key = f"{day:02d}"
                        status = days_data[day_key]
                        with cols[j]:
                            if status == 'hadir':
                                st.success(f"{day}\n✓")
                            elif status == 'izin':
                                st.info(f"{day}\n🔵")
                            else:
                                st.error(f"{day}\n✗")
    else:
        st.info("Belum ada data absensi")

def halaman_edit_siswa():
    if st.session_state.edit_student == 'new':
        student = None
        title = "Tambah Siswa Baru"
    else:
        student = next((s for s in st.session_state.students_kelas_1 if s['id'] == st.session_state.edit_student), None)
        title = f"Edit Data - {student['nama_lengkap'] if student else ''}"
    
    col1, col2 = st.columns([1, 11])
    with col1:
        if st.button("←", key="back_edit"):
            st.session_state.edit_student = None
            st.rerun()
    
    st.markdown(f"""
    <div class="dashboard-header">
        <h1 class="dashboard-title">{title}</h1>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("form_siswa"):
        col1, col2 = st.columns(2)
        
        with col1:
            nama_lengkap = st.text_input("Nama Lengkap", value=student['nama_lengkap'] if student else "")
            nik = st.text_input("NIK", value=student['nik'] if student else "")
            nisn = st.text_input("NIS/NISN", value=student['nisn'] if student else "")
            alamat = st.text_area("Alamat", value=student['alamat'] if student else "")
            nama_ibu = st.text_input("Nama Ibu", value=student['nama_ibu'] if student else "")
        
        with col2:
            nama_ayah = st.text_input("Nama Ayah", value=student['nama_ayah'] if student else "")
            alamat_ortu = st.text_area("Alamat Orang Tua", value=student['alamat_ortu'] if student else "")
            kartu_keluarga = st.text_input("Kartu Keluarga", value=student['kartu_keluarga'] if student else "")
            akta = st.text_input("Akta Kelahiran", value=student['akta_kelahiran'] if student else "")
            jenis_kelamin = st.selectbox("Jenis Kelamin", ["Siswa", "Siswi"], 
                                        index=0 if not student or student['jenis_kelamin'] == "Siswa" else 1)
        
        submitted = st.form_submit_button("💾 Simpan", use_container_width=True)
        
        if submitted:
            if student:
                # Update existing student
                student['nama_lengkap'] = nama_lengkap
                student['nik'] = nik
                student['nisn'] = nisn
                student['alamat'] = alamat
                student['nama_ibu'] = nama_ibu
                student['nama_ayah'] = nama_ayah
                student['alamat_ortu'] = alamat_ortu
                student['kartu_keluarga'] = kartu_keluarga
                student['akta_kelahiran'] = akta
                student['jenis_kelamin'] = jenis_kelamin
                st.success("Data siswa berhasil diupdate!")
            else:
                # Add new student
                new_id = max([s['id'] for s in st.session_state.students_kelas_1]) + 1 if st.session_state.students_kelas_1 else 1
                new_student = {
                    'id': new_id,
                    'nama_lengkap': nama_lengkap,
                    'nik': nik,
                    'nisn': nisn,
                    'alamat': alamat,
                    'nama_ibu': nama_ibu,
                    'nama_ayah': nama_ayah,
                    'alamat_ortu': alamat_ortu,
                    'kartu_keluarga': kartu_keluarga,
                    'akta_kelahiran': akta,
                    'jenis_kelamin': jenis_kelamin,
                    'kelas': '1',
                    'absensi': {}
                }
                st.session_state.students_kelas_1.append(new_student)
                st.success("Siswa baru berhasil ditambahkan!")
            
            st.session_state.edit_student = None
            st.rerun()

# Layout Utama
col1, col2 = st.columns([1, 11])
with col1:
    if st.button("←", key="back_to_dashboard", help="Kembali ke Dashboard"):
        st.switch_page("pages/1_dashboard.py")

with col2:
    st.title("Data Siswa Kelas 1")

# Tampilkan halaman yang sesuai
if st.session_state.show_notes:
    halaman_rekap_absensi()
elif st.session_state.edit_student:
    halaman_edit_siswa()
else:
    # Search, Bulan, dan Tahun
    col1, col2, col3, col4 = st.columns([3, 1.5, 1, 1])
    with col1:
        search = st.text_input("", placeholder="Cari nama siswa...", 
                             label_visibility="collapsed", key="search_siswa")
    with col2:
        bulan = st.selectbox("Bulan", 
                            range(1, 13),
                            format_func=lambda x: get_month_name(x),
                            index=st.session_state.selected_month - 1,
                            label_visibility="collapsed",
                            key="select_bulan")
        st.session_state.selected_month = bulan
    with col3:
        tahun = st.selectbox("Tahun",
                            range(2020, 2031),
                            index=st.session_state.selected_year - 2020,
                            label_visibility="collapsed",
                            key="select_tahun")
        st.session_state.selected_year = tahun
    with col4:
        if st.button("➕ Tambah", use_container_width=False, key="add_student", help="Tambah Siswa"):
            st.session_state.edit_student = 'new'
            st.rerun()
    
    # Filter berdasarkan pencarian
    students = st.session_state.students_kelas_1
    if search:
        students = [s for s in students if search.lower() in s['nama_lengkap'].lower()]
    
    # Tampilkan tabel data siswa
    halaman_data_siswa(students)