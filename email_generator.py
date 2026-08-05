import streamlit as st
from config import llm

st.set_page_config(
    page_title="Professional Email Generator"
)
st.title("Professional Email Generator")
prompt = st.text_area("enter your text")

if st.button("Generate Email"):
    if prompt:
        respone = llm.invoke(prompt)
        st.header("Generated Email")
        st.write(respone.text)
    else:
        st.warning("Please enter a prompt.")

