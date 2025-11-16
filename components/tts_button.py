import streamlit as st
import streamlit.components.v1 as components
import uuid

def tts_button(label, text):
    clicked = st.button(label, key=label)
    if clicked:
        # generate a unique ID so Streamlit treats it as "new component" each time
        # this allows audio to play if the same button is clicked again
        uid = uuid.uuid4().hex

        components.html(
            f"""
            <div id="{uid}"></div>
            <script>
                const utter = new SpeechSynthesisUtterance("{text}");
                utter.lang = "en-US";
                utter.pitch = 2;
                utter.rate = 1;
                window.speechSynthesis.cancel();
                window.speechSynthesis.speak(utter);
            </script>
            """,
            height=0,
        )





