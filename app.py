import streamlit as st
import base64

def img_to_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

image_base64 = img_to_base64("assets/logo.png")

st.markdown(
    f"""
    <style>
    [data-testid="stSidebar"] {{
        display: none;
    }}

    .center-logo {{
        display: flex;
        justify-content: center;
        align-items: center;
        margin-top: 30px;
        margin-bottom: 10px;
    }}
    .center-logo img {{
        width: 330px;
        display: block;
        margin-left: auto;
        margin-right: auto;
    }}
    </style>

    <div class="center-logo">
        <img src="data:image/png;base64,{image_base64}" alt="Logo">
    </div>
    """,
    unsafe_allow_html=True
)

def add_bg_from_local(image_file):
    with open(image_file, "rb") as file:
        encoded_string = base64.b64encode(file.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded_string}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

def login_page():
    add_bg_from_local("assets/background.png")

    st.markdown(
        """
        <h4 style="text-align:center; color:green; margin-top:10px;">
            Selamat Datang di Aplikasi MI Roudlotul Ihsan
        </h4>
        """,
        unsafe_allow_html=True
    )

    st.markdown("""
        <style>
        .login-box {{
            text-align: center;
            margin: 120px auto;
            padding: 40px 60px;
            width: 200px;
            border-radius: 20px;
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
        }}
                
        .login-input input {{
            width: 80% !important;
            height: 45px;
            border-radius: 10px;
            border: none;
            box-shadow: 2px 2px 6px #c9c9c9;
            margin-bottom: 15px;
            text-align: center;
            font-size: 16px;
        }}
        .login-button button {{
            width: 80% !important;
            height: 45px;
            border-radius: 10px;
            background-color: #4C763B;
            color: white;
            font-weight: 600;
            border: none;
            box-shadow: 2px 2px 6px #a5b9a5;
            cursor: pointer;
            transition: all 0.3s ease;
        }}
        .login-button button:hover {{
            background-color: #3a5e2f;
            transform: scale(1.03);
        }}
        </style>
    """, unsafe_allow_html=True)

    user = st.text_input("User", key="user_input", label_visibility="collapsed", placeholder="User")
    password = st.text_input("Password", type="password", key="pass_input", label_visibility="collapsed", placeholder="Password")

    login = st.button("Login", key="login_btn")
    if login:
        if user == "admin" and password == "123":
            st.session_state['logged_in'] = True
            st.session_state['user'] = user
            st.success("Login berhasil!")
            st.switch_page("pages/1_dashboard.py")
        else:
            st.error("Username atau password salah!")

    st.markdown('</div>', unsafe_allow_html=True)


if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

if not st.session_state.logged_in:
    login_page()
else:
    st.switch_page("pages/1_dashboard.py")