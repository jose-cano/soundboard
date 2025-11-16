import streamlit as st
from components.tts_button import tts_button
from components.styles import inject_core_css

st.title("💬 Core Communication")

inject_core_css()

phrases = {
    "Hello": "Hello!",
    "More": "More please.",
    "Help": "I need help.",
    "Yes": "Yes!",
    "No": "No!",
    "Stop": "Stop!",
    "Thank You": "Thank you!",
}

cols = st.columns(3)

for i, (label, text) in enumerate(phrases.items()):
    with cols[i % 3]:
        tts_button(label, text)
