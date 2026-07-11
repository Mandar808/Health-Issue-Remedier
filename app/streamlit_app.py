import streamlit as st
from app.chatbot import ask
from app.memory import memory

st.set_page_config(
    page_title="Health Issue Remedier",
    page_icon="🩺",
    layout="wide",
)

st.title("🩺 Health Issue Remedier")
st.caption("AI-powered Millet & Health Assistant")

# ---------------- Sidebar ---------------- #

with st.sidebar:
    st.header("Settings")

    if st.button("🗑 Clear Chat"):
        memory.clear()
        st.session_state.messages = []

    st.success("🟢 Local Llama 3.2")
    st.info("📄 Knowledge Base: English Protocol Book")

# ---------------- Chat History ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- User Input ---------------- #

prompt = st.chat_input("Ask a question...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = ask(prompt)

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )