
import streamlit as st


def aplicar_estilos():
    st.markdown("""
    <style>

        .stApp {
            background-color: #F4F7FB;
            color: #172B4D;
        }

        [data-testid="stSidebar"] {
            background-color: #102A43;
        }

        [data-testid="stSidebar"] * {
            color: white !important;
        }

        h1, h2, h3 {
            color: #102A43 !important;
        }

        .encabezado {
            background: linear-gradient(
                120deg, #102A43, #167D8D
            );
            padding: 30px;
            border-radius: 15px;
            color: white;
            margin-bottom: 25px;
        }

        .encabezado h2,
        .encabezado h2 * {
            color: #FFFFFF !important;
        }

        .tarjeta {
            background: white;
            padding: 22px;
            border-radius: 12px;
            border: 1px solid #DEE5ED;
            box-shadow: 0 4px 12px #00000008;
            color: #102A43;
            transition: all 0.25s ease;
        }

        .tarjeta:hover {
            border-color: #167D8D;
            box-shadow: 0 6px 20px #167D8D20;
            transform: translateY(-3px);
        }

        .stButton > button {
            background-color: #167D8D;
            color: white;
            border-radius: 8px;
            border: none;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

    </style>
    """, unsafe_allow_html=True)
