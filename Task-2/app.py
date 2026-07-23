import streamlit as st

from data.faqs import FAQs

from utils.chatbot import (
    get_response
)

st.set_page_config(
    page_title="FAQ Chatbot"
)

st.title(
    "🤖 AI FAQ Chatbot"
)

st.write(
    "CodeAlpha Internship Task 2"
)

user_input = st.text_input(
    "Ask a Question"
)

if st.button(
        "Send"
):

    if user_input:

        response, score = (
            get_response(
                user_input,
                FAQs
            )
        )

        st.chat_message(
            "user"
        ).write(
            user_input
        )

        st.chat_message(
            "assistant"
        ).write(
            response
        )

        st.info(
            f"Confidence Score: {score:.2f}"
        )