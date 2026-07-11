import streamlit as st
from app.chatbot import ask
from app.memory import memory

# ----------------------------
# Page Configuration
# ----------------------------

st.set_page_config(
    page_title="Health Issue Remedier",
    page_icon="🩺",
    layout="wide",
)

# ----------------------------
# Custom CSS
# ----------------------------

st.markdown("""
<style>

.block-container{
    padding-top:1rem;
    max-width:1100px;
}

.title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#1b8a5a;
}

.subtitle{
    text-align:center;
    color:#666;
    font-size:18px;
    margin-bottom:30px;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
    padding:20px;
}

div[data-testid="stSidebar"]{
    background:#f7f7f7;
}

.stChatMessage{
    border-radius:12px;
}

.metric-box{
    background:#f5f5f5;
    padding:12px;
    border-radius:10px;
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------

st.markdown(
    "<div class='title'>🩺 Health Issue Remedier</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>AI Powered Millet & Health Assistant (Local LLM)</div>",
    unsafe_allow_html=True
)

# ----------------------------
# Sidebar
# ----------------------------

with st.sidebar:

    st.header("⚙️ Dashboard")

    st.success("🟢 Model Running")

    st.markdown("### 🤖 LLM")
    st.info("Phi-3 Mini (Local)")

    st.markdown("### 📚 Embedding")
    st.info("BAAI/bge-small-en-v1.5")

    st.markdown("### 💾 Vector Database")
    st.info("Qdrant Local")

    st.markdown("---")

    if st.button("🗑 Clear Chat", use_container_width=True):

        st.session_state.messages = []
        memory.clear()
        st.rerun()

    st.markdown("---")

    st.markdown("### 💡 Suggested Questions")

    questions = [

        "Which millet is recommended for diabetes?",

        "Benefits of Foxtail Millet",

        "Millets for thyroid",

        "Millets for PCOD",

        "Millets for constipation",

        "Daily routine suggested by Dr Khadar",

        "Foods to avoid",

        "Best millet for cholesterol"

    ]

    for q in questions:
        st.caption("• " + q)

    st.markdown("---")

    total_messages = len(st.session_state.get("messages", []))

    st.metric("Conversation Messages", total_messages)

# ----------------------------
# Chat History
# ----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        if "📄 Sources" in msg["content"]:

            answer, sources = msg["content"].split("📄 Sources", 1)

            st.markdown(answer)

            with st.expander("📄 Sources"):

                st.markdown(sources)

        else:

            st.markdown(msg["content"])

# ----------------------------
# Chat Input
# ----------------------------

prompt = st.chat_input(
    "Ask anything about Millets and Health..."
)

if prompt:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):

        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Searching the knowledge base..."):

            try:

                answer = ask(prompt)

                if "📄 Sources" in answer:

                    response, sources = answer.split("📄 Sources", 1)

                    st.markdown(response)

                    with st.expander("📄 Sources"):

                        st.markdown(sources)

                else:

                    st.markdown(answer)

            except Exception as e:

                answer = f"❌ Error:\n\n{str(e)}"

                st.error(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

# ----------------------------
# Footer
# ----------------------------

st.markdown("---")

st.markdown(
"""
<div class="footer">

<b>Health Issue Remedier</b><br>

Built with ❤️ using Streamlit • LlamaIndex • Qdrant • Ollama • Phi-3 Mini

</div>
""",
unsafe_allow_html=True
)