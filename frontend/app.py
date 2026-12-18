import streamlit as st
import requests
import hashlib

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #1E1B3A);
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #D1D5DB;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: white;
}

[data-testid="stSidebar"] hr {
    border-color: #374151;
}

[data-testid="stSidebar"] {
    min-width: 280px;
}

.stApp {
    background-color: #FAFAFE;
}
</style>
""", unsafe_allow_html=True)

API_URL = "http://127.0.0.1:8000"

if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "uploaded_file_hash" not in st.session_state:
    st.session_state.uploaded_file_hash = None


with st.sidebar:
    st.markdown("""
    <div style="padding: 15px 0 25px 0;">
        <h2 style="color: white; margin-bottom: 0;">
            📚 StudyBuddy
        </h2>
        <p style="color: #9CA3AF; font-size: 13px;">
            Your AI learning companion
        </p>
    </div>
    <hr style="border-color: #374151;">
    """, unsafe_allow_html=True)

    st.markdown("### Workspace")

    st.markdown("""
    <div style="background:#292044; padding:12px;
                border-radius:10px; margin:10px 0;">
        <span style="color:#C4B5FD;">🏠 &nbsp; Home</span>
    </div>

    <div style="padding:12px; color:#D1D5DB;">
        📄 &nbsp; My Documents
    </div>

    <div style="padding:12px; color:#D1D5DB;">
        💬 &nbsp; Chat History
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("### Current Document")

    if st.session_state.document_id:
        st.success("Document ready")
    else:
        st.info("No document uploaded")

    st.markdown("""
    <br>
    <hr>
    <p style="color:#9CA3AF; font-size:12px;">
        StudyBuddy AI v1.0<br>
        Made for smarter learning.
    </p>
    """, unsafe_allow_html=True)


col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image(
        "frontend/assets/studybuddy_logo.webp",
        use_container_width=True
    )

st.markdown(
    "<p style='text-align:center; color:#777;'>"
    "Your personal AI study companion"
    "</p>",
    unsafe_allow_html=True
)


uploaded_file = st.file_uploader(
    "Upload your study PDF",
    type=["pdf"]
)

if uploaded_file:
    file_bytes = uploaded_file.getvalue()
    file_hash = hashlib.sha256(file_bytes).hexdigest()

    if file_hash != st.session_state.uploaded_file_hash:
        files = {
            "file": (
                uploaded_file.name,
                file_bytes,
                "application/pdf"
            )
        }

        try:
            response = requests.post(
                f"{API_URL}/upload",
                files=files
            )

            if response.status_code == 200:
                data = response.json()

                st.session_state.document_id = data["document_id"]
                st.session_state.uploaded_file_hash = file_hash
                st.session_state.messages = []

                st.success("PDF processed successfully!")

            else:
                st.error(f"Upload failed: {response.text}")

        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the backend.")

    else:
        st.success("PDF already uploaded!")


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_question = st.chat_input(
    "Ask a question...",
    disabled=not st.session_state.document_id
)

if user_question:
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    data = {
        "document_id": st.session_state.document_id,
        "query": user_question
    }

    try:
        response = requests.post(
            f"{API_URL}/ask",
            json=data
        )

        if response.status_code == 200:
            answer = response.json()["answer"]

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            st.rerun()

        else:
            st.error(f"Something went wrong: {response.text}")

    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the backend.")
