import streamlit as st

st.set_page_config(
    page_title="Симуляция гравитации — Солнечная система",
    page_icon="🪐",
    layout="wide",
)

st.markdown("""
    <style>
    /* Убираем внутренний отступ у главного контейнера приложения */
    .stMainBlockContainer {
        padding-top: 1rem !important; /* Уменьшаем отступ сверху до минимума */
        padding-bottom: 2rem !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.set_page_config(layout="wide")

st.markdown(
    """
    <style>
    [data-testid="stSidebarNav"] a span {
        font-size: 19px !important;
        font-weight: 500 !important;
        color: #0A0F44 !important;
    }
    [data-testid="collapsedControl"] {
        display: none !important;
    </style>
""",
    unsafe_allow_html=True,
)

pages = [
    st.Page("home.py", title="Главная", default=True),
    st.Page("statistics.py", title="Графики и вычисления"),
    st.Page("program_structure.py", title="Устройство программы"),
]

nav = st.navigation(pages)
nav.run()