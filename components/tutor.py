import streamlit as st

def render_tutor_placeholder(context_label="this module"):
    st.subheader("AI Tutor")
    st.info(
        "Coming in a later version: an AI tutor grounded in the course content, "
        "with optional access to approved external sources and learner progress."
    )
    st.text_area(
        "Ask the future tutor a question",
        placeholder=f"Example: Explain the most important idea in {context_label} using a utility-bill example.",
        disabled=True
    )
    st.button("Ask tutor", disabled=True)
