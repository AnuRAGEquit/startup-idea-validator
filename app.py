import streamlit as st
from validator import validate_startup_idea

st.set_page_config(page_title="Startup Idea Validator", layout="centered")
st.title("🚀 Startup Idea Validator")
st.write("Enter a startup idea and get insights instantly.")

idea_input = st.text_area("Enter your startup idea", height=150)

if st.button("Validate Idea") and idea_input:
    with st.spinner("Analyzing your idea..."):
        try:
            result = validate_startup_idea(idea_input)
            st.markdown(result)
        except Exception as e:
            st.error(f"Error: {e}")