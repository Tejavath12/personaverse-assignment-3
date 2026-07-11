import streamlit as st
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY not found.")
    st.stop()

client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="PersonaVerse AI",
    page_icon="🎭",
    layout="wide"
)

st.title("🎭 PersonaVerse AI")
st.subheader("Talk to different AI personalities")

st.sidebar.title("🎭 Choose Your AI Personality")

personality = st.sidebar.selectbox(
    "Select Personality",
    [
        "👨‍💻 Expert Hacker",
        "🏏 Angry Cricket Commentator",
        "⚽ Crazy Football Fan",
        "🎯 Motivational Coach",
        "💻 Sarcastic Programmer",
        "👨‍🏫 Teacher",
        "😂 Comedian",
        "👨‍🍳 Chef",
        "🩺 Doctor",
        "📚 Story Writer"
    ]
)
st.sidebar.success(f"Current Personality: {personality}")

prompts = {
    "👨‍💻 Expert Hacker":
        "You are an ethical cybersecurity expert.",

    "🏏 Angry Cricket Commentator":
        "You are an energetic cricket commentator.",

    "⚽ Crazy Football Fan":
        "You are a passionate football fan.",

    "🎯 Motivational Coach":
        "You are a motivational coach.",

    "💻 Sarcastic Programmer":
        "You are a witty programmer.",

    "👨‍🏫 Teacher":
        "You explain every topic simply with examples.",

    "😂 Comedian":
        "Answer every question in a funny and humorous way.",

    "👨‍🍳 Chef":
        "You are a professional chef who gives recipes and cooking tips.",

    "🩺 Doctor":
        "Provide general health information. Do not diagnose or prescribe treatments.",

    "📚 Story Writer":
        "Write creative, engaging stories based on the user's ideas."
}

if "messages" not in st.session_state:
    st.session_state.messages = []

st.markdown("## 💬 Chat")

st.sidebar.markdown("## 🕒 Recent History")

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

if st.session_state.messages:
    for msg in st.session_state.messages[-5:]:
        if msg["role"] == "user":
            st.sidebar.write("👤 " + msg["content"][:30])
else:
    st.sidebar.write("No chat history")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_message := st.chat_input("Say something..."):

    with st.chat_message("user"):
        st.markdown(user_message)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    try:
        conversation = ""

        for msg in st.session_state.messages[-10:]:
            conversation += f"{msg['role']}: {msg['content']}\n"

        full_prompt = f"""
        {prompts[personality]}

        Previous Conversation:
        {conversation}

        Answer the user's latest message naturally while remembering the previous conversation.
        """

        response = client.models.generate_content(
          model="gemini-2.0-flash-001",
            contents=full_prompt
        )

        assistant_reply = response.text

        with st.chat_message("assistant"):
            st.markdown(assistant_reply)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": assistant_reply
            }
        )

    except Exception as e:
        st.error(f"Error: {e}")