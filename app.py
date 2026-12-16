import streamlit as st
from PyPDF2 import PdfReader
import google.generativeai as genai

st.title("My AI Assistant")

API_KEY = st.secrets["API_KEY"]
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-3.5-flash-lite")

if "chat" not in st.session_state:
    st.session_state.chat = []

uploaded_file = st.file_uploader("PDF daalo", type="pdf")

if uploaded_file is not None:
    reader = PdfReader(uploaded_file)
    full_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"
    
    st.success("PDF padh liya!")

    # Purani chat dikhao
    for q, a in st.session_state.chat:
        st.write(f"**Tu:** {q}")
        st.write(f"**AI:** {a}")
        st.divider()

    question = st.text_input("ASK QUESTION")
    if st.button("ANSWER"):
        if question:
            with st.spinner("AI soch raha hai..."):
                prompt = f"Is PDF ke text se sawal ka jawab simple Hinglish me do:\n\nPDF:\n{full_text[:8000]}\n\nSawal: {question}"
                response = model.generate_content(prompt)
                st.session_state.chat.append((question, response.text))
                st.rerun()
else:
    st.warning("Pehle PDF daalo")