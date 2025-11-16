import streamlit as st

def inject_global_css():
    st.markdown("""
    <style>
    body { background: #fffdf4; }
    .main { padding-top: 20px; }
    </style>
    """, unsafe_allow_html=True)

def inject_animal_css():
    st.markdown("""
    <style>
    .sound-tile {
        display: flex;
        flex-direction: column;
        align-items: center;
        background: #fffbea;
        border-radius: 20px;
        padding: 14px;
        box-shadow: 2px 4px 8px rgba(0,0,0,0.15);
        margin-bottom: 12px;
    }
    .sound-icon {
        width: 120px;
        margin-bottom: 12px;
    }
    button[kind="secondary"] {
        font-size: 22px !important;
    }
    </style>
    """, unsafe_allow_html=True)

def inject_core_css():
    st.markdown("""
    <style>
    /* Style all Streamlit buttons globally */
    div.stButton > button {
        all: unset;
        display: block;
        text-align: center;
        width: 100%;
        padding: 22px;
        margin-bottom: 18px;

        background: linear-gradient(180deg, #ffe066 0%, #ffcc33 100%);
        border-radius: 22px;
        border: 4px solid #ffb300;

        font-size: 28px;
        font-weight: 700;
        font-family: 'Arial Rounded MT Bold', sans-serif;
        color: #5a4500;

        cursor: pointer;
        box-shadow: 2px 4px 8px rgba(0,0,0,0.18);

        transition: transform 0.1s ease, background 0.15s ease;
        user-select: none;
    }

    div.stButton > button:hover {
        background: linear-gradient(180deg, #ffeb80 0%, #ffd34d 100%);
        transform: scale(1.04);
    }

    div.stButton > button:active {
        transform: scale(0.97);
        background: linear-gradient(180deg, #ffd24d 0%, #ffc233 100%);
    }
    </style>
    """, unsafe_allow_html=True)

