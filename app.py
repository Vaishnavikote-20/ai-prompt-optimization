import streamlit as st

st.set_page_config(page_title="AI Prompt Optimization Studio", layout="centered")

st.title("🚀 AI Prompt Optimization Studio")
st.markdown("Enhance and evaluate prompts using Generative AI concepts")

st.divider()

user_input = st.text_input("Enter a basic prompt:")

if user_input:
    optimized_prompt = f"Highly detailed, realistic, cinematic: {user_input}"

    st.subheader("Optimized Prompt")
    st.write(optimized_prompt)

    st.subheader("Comparison")
    st.write("Basic:", user_input)
    st.write("Optimized:", optimized_prompt)

    st.subheader("Insights")
    st.write("Optimized prompt improves clarity and detail.")