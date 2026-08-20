import streamlit as st

def render_section(section):
    st.markdown(f"### {section['heading']}")
    st.markdown(section.get("body", ""))

    if section.get("callout"):
        st.info(section["callout"])

    if section.get("reflection"):
        st.markdown("**Reflection prompt**")
        st.text_area(
            section["reflection"],
            key=f"reflection_{abs(hash(section['heading']))}",
            placeholder="Capture your thinking here. In V1 this is kept only in the current Streamlit session."
        )

    if section.get("exercise"):
        ex = section["exercise"]
        with st.expander("Interactive exercise", expanded=False):
            st.markdown(ex["prompt"])
            for item in ex.get("items", []):
                st.markdown(f"- {item}")
            st.caption("A scored version of this exercise can be added later without changing the application architecture.")
