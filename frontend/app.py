import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="ReadPath AI", page_icon="📚")
st.title("📚 ReadPath AI — Feynman RAG Tutor")

st.sidebar.header("📄 Upload Document")

uploaded = st.sidebar.file_uploader("Upload PDF", type=["pdf"])

if uploaded:
    files = {"file": uploaded}
    res = requests.post(f"{API_URL}/upload", files=files)

    if res.status_code == 200:
        st.sidebar.success("Document uploaded & indexed!")
    else:
        st.sidebar.error("Upload failed.")


st.write("### Ask your question")

question = st.text_input("Type your question here...")

mode = st.selectbox(
    "Explanation mode",
    ["kid", "student", "professional", "expert"]
)

if st.button("Ask"):
    data = {"question": question, "mode": mode}
    res = requests.post(f"{API_URL}/ask", data=data)

    
    st.write("RAW:", res.text)

    if res.status_code == 200:
        answer = res.json()["answer"]
        st.write("### 🧠 Answer")
        st.write(answer)
    else:
        st.error(res.text)
