
import streamlit as st
import requests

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

def translate_text(text, target):
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"en|{target}"
    }

    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()

    data = response.json()

    if data.get("responseStatus") != 200:
        raise Exception(data.get("responseDetails", "Translation failed"))

    return data["responseData"]["translatedText"]

text = st.text_area("Enter English Text")

target_language = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

if st.button("Translate"):
    if text.strip():
        try:
            with st.spinner("Translating..."):
                translated = translate_text(
                    text.strip(),
                    languages[target_language]
                )

            st.subheader("Translated Text")
            st.success(translated)

        except Exception as e:
            st.error(f"Translation failed: {e}")
    else:
        st.warning("Please enter some text.")
