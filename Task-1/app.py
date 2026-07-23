import streamlit as st

from utils.translator import (
    translate_text
)

from utils.tts import speak

st.set_page_config(
    page_title="CodeAlpha Translator",
    layout="wide"
)

st.title(
    "🌍 AI Language Translator"
)

st.write(
    "CodeAlpha Internship Task 1"
)

languages = {
    "English": "en",
    "Urdu": "ur",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Arabic": "ar",
    "Chinese": "zh-CN"
}

col1, col2 = st.columns(2)

with col1:

    source = st.selectbox(
        "Source Language",
        languages.keys()
    )

with col2:

    target = st.selectbox(
        "Target Language",
        languages.keys()
    )

text = st.text_area(
    "Enter Text"
)

if st.button(
        "Translate"
):

    if text:

        result = translate_text(
            text,
            languages[source],
            languages[target]
        )

        st.success(
            "Translation Complete!"
        )

        st.text_area(
            "Translated Text",
            result,
            height=150
        )

        if st.button(
                "Speak"
        ):
            speak(result)

        st.code(result)

if st.button(
        "Clear"
):
    st.rerun()