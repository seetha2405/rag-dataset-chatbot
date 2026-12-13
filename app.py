import streamlit as st
from src.chatbot import Chatbot

st.set_page_config(page_title="College FAQ Chatbot", page_icon="🎓", layout="centered")

st.markdown("""
<style>
.banner {background: linear-gradient(120deg, #1e3a8a, #2563eb); color: #fff;
         padding: 1.4rem 1.6rem; border-radius: 14px; margin-bottom: 1rem;}
.banner h1 {color: #fff; font-size: 1.9rem; margin: 0; padding: 0;}
.banner p {margin: .4rem 0 0; opacity: .9;}
</style>
<div class="banner">
  <h1>🎓 College FAQ Assistant</h1>
  <p>Ask about courses, admissions, fees, placements and facilities.</p>
</div>
""", unsafe_allow_html=True)

EXAMPLES = [
    "What courses are available?",
    "What is the admission process?",
    "What is the tuition fee for B.Tech?",
    "What facilities does the college offer?",
]


@st.cache_resource(show_spinner="Loading dataset and model...")
def load_bot():
    return Chatbot()


def show(message):
    avatar = "🧑‍🎓" if message["role"] == "user" else "🎓"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("📄 Retrieved source records"):
                for s in message["sources"]:
                    with st.container(border=True):
                        st.markdown(f"**CSV row {s['source_row']}**, similarity {s['score']:.2f}")
                        st.caption(s["text"])


try:
    bot = load_bot()
except Exception as error:
    st.error(f"Could not start the chatbot: {error}")
    st.stop()

st.session_state.setdefault("messages", [])

with st.sidebar:
    st.header("⚙️ Settings")
    top_k = st.slider("Records to retrieve (top-k)", 1, 5, 3)
    threshold = st.slider("Similarity threshold", 0.0, 0.8, 0.35, 0.05)
    if st.button("🗑️ Clear chat", width="stretch"):
        st.session_state.messages = []
    st.divider()
    st.caption(f"Dataset: {len(bot.documents)} FAQ records")
    st.caption("Answers come only from the dataset.")

clicked = None
if not st.session_state.messages:
    st.markdown("**Try one of these questions**")
    columns = st.columns(2)
    for i, example in enumerate(EXAMPLES):
        if columns[i % 2].button(example, width="stretch"):
            clicked = example

typed = st.chat_input("Type your question")
question = typed or clicked

for m in st.session_state.messages:
    show(m)

if question:
    user = {"role": "user", "content": question}
    st.session_state.messages.append(user)
    show(user)
    try:
        with st.spinner("Searching the dataset..."):
            result = bot.ask(question, top_k, threshold)
        reply = {"role": "assistant", "content": result["answer"], "sources": result["sources"]}
    except Exception as error:
        reply = {"role": "assistant", "content": f"Something went wrong: {error}"}
    st.session_state.messages.append(reply)
    st.rerun()