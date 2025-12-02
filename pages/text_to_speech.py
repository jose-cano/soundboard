import streamlit as st
import streamlit.components.v1 as components
import uuid

text = st.text_input("Enter your message:")

# Play button
if st.button("Play"):
    if text.strip():
        uid = uuid.uuid4().hex  # force new HTML block each press

        components.html(
            f"""
            <div id="{uid}"></div>
            <script>
                const utter = new SpeechSynthesisUtterance("{text}");
                utter.lang = "en-US";
                utter.pitch = 2;
                utter.rate = 1;

                window.speechSynthesis.cancel();  // stop others
                window.speechSynthesis.speak(utter); // speak
            </script>
            """,
            height=0,
        )

# import streamlit as st
# import streamlit.components.v1 as components
# import uuid
#
# st.title("🔊 Browser TTS with Real Voice Dropdown")
#
# text = st.text_input("Enter text:", "Hello!")
#
# # When Play is clicked → load the browser voice list + TTS in JS
# if st.button("Play"):
#     uid = uuid.uuid4().hex
#
#     components.html(
#         f"""
#         <div>
#             <label for="voiceSelect">Choose a voice:</label>
#             <select id="voiceSelect"></select>
#         </div>
#
#         <script>
#             // Load voices asynchronously
#             function loadVoices() {{
#                 return new Promise(resolve => {{
#                     let voices = speechSynthesis.getVoices();
#                     if (voices.length) resolve(voices);
#                     else {{
#                         speechSynthesis.onvoiceschanged = () => resolve(speechSynthesis.getVoices());
#                     }}
#                 }});
#             }}
#
#             async function init() {{
#                 const voices = await loadVoices();
#                 const select = document.getElementById("voiceSelect");
#
#                 // Populate dropdown
#                 voices.forEach((v, i) => {{
#                     let option = document.createElement("option");
#                     option.value = i;
#                     option.text = v.name + " (" + v.lang + ")";
#                     select.appendChild(option);
#                 }});
#
#                 // Auto speak immediately (and again if user selects a different voice)
#                 function speakSelected() {{
#                     const idx = select.value;
#                     const utter = new SpeechSynthesisUtterance("{text}");
#                     utter.voice = voices[idx];
#                     utter.pitch = 1;
#                     utter.rate = 1;
#                     speechSynthesis.cancel();
#                     speechSynthesis.speak(utter);
#                 }}
#
#                 // Speak now:
#                 speakSelected();
#
#                 // And speak again when user changes the voice:
#                 select.onchange = speakSelected;
#             }}
#
#             init();
#         </script>
#         """,
#         height=200,
#     )
