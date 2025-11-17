import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

st.title("🌐 Language Translation Tool")

text_to_translate = st.text_area("Enter text to translate:")

source_lang = st.selectbox("Source Language", ["auto", "en", "fr", "es", "de", "si"])
target_lang = st.selectbox("Target Language", ["en", "fr", "es", "de", "si"])

if st.button("Translate"):
    if text_to_translate:
        try:
            translated_text = GoogleTranslator(source=source_lang, target=target_lang).translate(text_to_translate)

            st.success("Translation:")
            st.write(translated_text)

            # Text to speech
            tts = gTTS(translated_text, lang=target_lang)
            tts.save("translation.mp3")
            st.audio("translation.mp3")

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter some text!")
