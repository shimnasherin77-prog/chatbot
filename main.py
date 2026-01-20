import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("❌ Please add GEMINI_API_KEY to .env file!")
else:
    client = genai.Client(api_key=api_key)

# Page config
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖", layout="wide")
st.title("🤖 Gemini Chatbot")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Input
user_input = st.text_input("You:", "")

if user_input:
    # Add user message to history
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    try:
        # Include previous chat for context
        conversation_text = ""
        for msg in st.session_state.chat_history:
            role = "User" if msg["role"] == "user" else "Bot"
            conversation_text += f"{role}: {msg['content']}\n"

        # Generate response from Gemini
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # replace with your available model
            contents=conversation_text
        )

        bot_reply = response.text.strip()

        # Add bot message to history
        st.session_state.chat_history.append({"role": "bot", "content": bot_reply})

    except Exception as e:
        st.error(f"Error: {e}")

# Display chat in bubble style
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(f'<div style="background-color:#DCF8C6; padding:10px; border-radius:10px; margin:5px; width:fit-content;">{msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div style="background-color:#FFF; padding:10px; border-radius:10px; margin:5px; width:fit-content;">{msg["content"]}</div>', unsafe_allow_html=True)
