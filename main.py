
from fastapi import FastAPI, HTTPException
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

app = FastAPI()

# Configure OpenAI client
client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url="https://api.ai.kodekloud.com/v1"
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Chatbot API"}

@app.post("/chat/")
def chat_with_bot(user_input: str):
    try:
        response = client.chat.completions.create(
            model="gpt-6-luna",
            messages=[
                {"role": "user", "content": user_input}
            ]
        )

        return {
            "bot_response": response.choices[0].message.content
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
