import streamlit as st
import streamlit.components.v1 as components
from components.utils import file_to_base64
import uuid

# Reusable autoplay sound tile.
def sound_tile(label, icon_path, sound_path):
    icon_b64 = file_to_base64(icon_path)

    # Image tile
    st.markdown(
        f"""
        <div class="sound-tile">
            <img src="data:image/png;base64,{icon_b64}" class="sound-icon">
        </div>
        """,
        unsafe_allow_html=True
    )

    # Button
    if st.button(label, key=label):
        sound_b64 = file_to_base64(sound_path)
        uid = uuid.uuid4().hex

        components.html(
            f"""
            <audio id="{uid}" autoplay>
                <source src="data:audio/mp3;base64,{sound_b64}" type="audio/mp3">
            </audio>
            """,
            height=0
        )
