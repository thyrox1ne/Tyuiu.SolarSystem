import streamlit as st


def apply_custom_styles() -> None:
    st.markdown(
        """
        <style>
        /* Текст и иконки внутри поля выбора планеты (selectbox) */
        [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
        [data-testid="stSelectbox"] div[data-baseweb="select"] * {
            color: #FFFFFF !important;
        }
        [data-testid="stSelectbox"] svg,
        [data-testid="stSelectbox"] svg * {
            fill: #FFFFFF !important;
            color: #FFFFFF !important;
        }

        /* Выпадающий список при открытии selectbox */
        div[data-baseweb="popover"] li,
        div[data-baseweb="popover"] li *,
        ul[role="listbox"] li,
        ul[role="listbox"] li * {
            color: #FFFFFF !important;
        }

        /* Кнопка сворачивания/разворачивания сайдбара */
        button[data-testid="stBaseButton-headerNoPadding"],
        button[data-testid="stBaseButton-headerNoPadding"] *,
        button[data-testid="collapsedControl"],
        button[data-testid="collapsedControl"] *,
        [data-testid="stSidebarCollapseButton"] button,
        [data-testid="stSidebarCollapseButton"] * {
            color: #FFFFFF !important;
            fill: #FFFFFF !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )