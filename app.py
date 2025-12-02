import streamlit as st
from components.styles import inject_global_css

st.set_page_config(page_title="Kids Soundboard", layout="wide")

inject_global_css()

st.title("🎵 Kids Soundboard")

st.markdown("""
Welcome! Use the navigation on the top to explore:
- 💬 Core Communication
- 🐾 Animal Sounds
""")

pg = st.navigation(['pages/core.py',
                    'pages/animals.py',
                    'pages/text_to_speech.py'], position='top')
pg.run()