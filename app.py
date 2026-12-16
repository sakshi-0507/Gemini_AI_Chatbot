
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Step 1: Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Step 2: Page configuration
st.set_page_config(page_title="Gemini AI Chatbot")

st.title("Gemini AI Chatbot")
st.write("Ask me anything!")

if not api_key:
    st.error("API key not found. Check your .env file.")
    st.stop()

# Step 3: Create client and chat session once
@st.cache_resource
def create_chatbot(key):
    client = genai.Client(api_key=key)

    chat = client.chats.create(
        model="gemini-3.5-flash-lite"
    )

    return client, chat

client, chat = create_chatbot(api_key)

# Step 4: Store messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Step 5: Display conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Step 6: User input
user_input = st.chat_input("Type your question here...")

if user_input:

    with st.chat_message("user"):
        st.write(user_input)

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    try:
        # Step 7: Send question to Gemini
        response = chat.send_message(user_input)

        answer = response.text

        # Step 8: Display answer
        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")
