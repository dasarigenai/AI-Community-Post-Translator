import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="AI Community Post Translator",
    page_icon="🌐"
)

st.title("🌐 AI Community Post Translator")

languages = {
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml"
}

text = st.text_area("Enter English Text")

target_language = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

if st.button("Translate"):
    if text.strip():
        translated = GoogleTranslator(
            source="en",
            target=languages[target_language]
        ).translate(text)

        st.subheader("Translated Text")
        st.success(translated)
    else:
        st.warning("Please enter some text.")