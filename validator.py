# from openai import OpenAI
from prompts import idea_analysis_prompt
import requests
# import os
# from dotenv import load_dotenv

# load_dotenv()  # Reads .env for API key

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
OLLAMA_URL = "http://localhost:11434/api/chat"

def validate_startup_idea(idea: str) -> str:
    prompt = idea_analysis_prompt(idea)

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",  # or "llama3" if you downloaded that
            "messages": [
                {"role": "system", "content": "You are a helpful and analytical startup advisor."},
                {"role": "user", "content": prompt}
            ],
            "stream": False
        }
    )

    result = response.json()
    return result["message"]["content"].strip()