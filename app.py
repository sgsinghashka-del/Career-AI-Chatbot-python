import os
from openai import OpenAI
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ✅ DEBUG CHECK (ADD THIS LINE HERE)
print("API Key Loaded:", os.getenv("OPENAI_API_KEY") is not None)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



# File to store chat history
CHAT_HISTORY_FILE = "chat_history.txt"

# System prompt (defines chatbot behavior)
SYSTEM_PROMPT = (
    "You are an AI Career Guidance Assistant. "
    "Help users with career paths, skill roadmaps, resume tips, "
    "GitHub improvement advice, and project ideas."
)

# Save chat history
def save_chat(role, message):
    with open(CHAT_HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{datetime.now()}] {role.upper()}: {message}\n")

# Chatbot function
def career_chatbot(user_input, conversation):
    conversation.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=conversation,
        temperature=0.7
    )

    reply = response.choices[0].message.content
    conversation.append({"role": "assistant", "content": reply})

    # Save to history
    save_chat("user", user_input)
    save_chat("assistant", reply)

    return reply

# Main Program
print("🤖 AI CareerBot (Type 'exit' to quit)\n")

conversation = [{"role": "system", "content": SYSTEM_PROMPT}]

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("CareerBot: Goodbye! Best of luck with your career 🚀")
        break

    reply = career_chatbot(user_input, conversation)
    print("CareerBot:", reply)