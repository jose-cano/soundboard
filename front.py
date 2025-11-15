import streamlit as st
import streamlit.components.v1 as components
import base64, uuid
from pathlib import Path

def file_to_base64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()

st.set_page_config(page_title="Kids Soundboard", layout="wide")
st.title("🐾 Kids Soundboard")

SOUNDS = {
    "Dog": ("icons/dog.png", "sounds/dog.mp3"),
    "Cat": ("icons/cat.png", "sounds/cat.mp3"),
    "Cow": ("icons/cow.png", "sounds/cow.mp3"),
    "Lion": ("icons/lion.png", "sounds/lion.mp3"),
    "Duck": ("icons/duck.png", "sounds/duck.mp3"),
    "Sheep": ("icons/sheep.png", "sounds/sheep.mp3"),
}

# CSS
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
.sound-button {
    font-size: 22px;
    font-weight: 600;
    padding: 14px;
    border-radius: 20px;
    background-color: #ffdd57;
    border: 3px solid #ffaa00;
    cursor: pointer;
    width: 100%;
    text-align: center;
    transition: 0.15s;
}
.sound-button:hover {
    background-color: #ffe680;
    transform: scale(1.04);
}
</style>
""", unsafe_allow_html=True)

cols = st.columns(3)

for i, (name, (icon_path, sound_path)) in enumerate(SOUNDS.items()):

    # specifies column within the row (0, 1, 2)
    with cols[i % 3]:

        icon_b64 = file_to_base64(icon_path)

        st.markdown(
            f"""
            <div class="sound-tile">
                <img src="data:image/png;base64,{icon_b64}" class="sound-icon">
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(name, key=name, help=f"Play {name} sound"):
            sound_b64 = file_to_base64(sound_path)
            unique_id = uuid.uuid4().hex
            components.html(
                f"""
                <audio id="{unique_id}" autoplay>
                    <source src="data:audio/mp3;base64,{sound_b64}" type="audio/mp3">
                </audio>
                """,
                height=0
            )

