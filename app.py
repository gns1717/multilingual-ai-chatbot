import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os


# Load environment variables

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("⚠️ Please set your OPENAI_API_KEY in a .env file.")
    st.stop()

client = OpenAI(api_key=api_key)


# Hide Streamlit default UI elements

st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)


# Custom Header Section

st.markdown("""
    <h1 style='text-align: center; color: #4CAF50;'>
        🤖 GNS <span style='color:#00BFFF;'>OpenAI Assistant</span>
    </h1>
    <p style='text-align: center; color: gray;'>
        Your friendly AI chatbot — now supports multiple languages!
    </p>
""", unsafe_allow_html=True)


# Language Selection + Memory

if "language" not in st.session_state:
    st.session_state.language = "Auto"

language = st.selectbox(
    "🌐 Choose your language:",
    ["Auto", "English", "Hindi", "Spanish", "French", "German", "Japanese"],
    index=["Auto", "English", "Hindi", "Spanish", "French", "German", "Japanese"].index(st.session_state.language)
)

st.session_state.language = language

if language == "Auto":
    system_prompt = "You are a helpful multilingual chatbot. Detect the user's language and respond in the same language."
else:
    system_prompt = f"You are a helpful chatbot. Always reply in {language}."


# Chat State Management

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello 👋! How can I help you today?"}
    ]

# Display chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])


# User Input

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": system_prompt}] + st.session_state.messages
    )

    reply = response.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
