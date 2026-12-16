
import os
from dotenv import load_dotenv
from google import genai

# Step 1: Load environment variables
load_dotenv()

# Step 2: Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Step 3: Connect with Gemini
client = genai.Client(api_key=api_key)

# Step 4: Create a chat session
chat = client.chats.create(
    model="gemini-3.8-flash"
)

print("Welcome to Gemini AI Chatbot!")
print("Type 'exit' to stop the chatbot.")

# Step 5: Start conversation
while True:

    user_input = input("You: ")

    # Step 6: Stop chatbot
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    try:
        # Step 7: Send message to Gemini
        response = chat.send_message(user_input)

        # Step 8: Display AI response
        print("Chatbot:", response.text)

    except Exception as e:
        print("Something went wrong:", e)