import streamlit as st
from components.audio_tile import sound_tile
from components.styles import inject_animal_css

inject_animal_css()

SOUNDS = {
    "Dog": ("icons/dog.png", "sounds/dog.mp3"),
    "Cat": ("icons/cat.png", "sounds/cat.mp3"),
    "Cow": ("icons/cow.png", "sounds/cow.mp3"),
    "Lion": ("icons/lion.png", "sounds/lion.mp3"),
    "Duck": ("icons/duck.png", "sounds/duck.mp3"),
    "Sheep": ("icons/sheep.png", "sounds/sheep.mp3"),
}

cols = st.columns(3)

for i, (label, (icon, sound)) in enumerate(SOUNDS.items()):
    # specifies column within the row (0, 1, 2)
    with cols[i % 3]:
        sound_tile(label, icon, sound)

