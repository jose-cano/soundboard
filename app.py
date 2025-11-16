import streamlit as st
from components.styles import inject_global_css

st.set_page_config(page_title="Kids Soundboard", layout="wide")

inject_global_css()

st.title("🎵 Kids Soundboard")

st.markdown("""
Welcome! Use the navigation on the left to explore:
- 🐾 Animal Sounds
- 💬 Core Communication
""")