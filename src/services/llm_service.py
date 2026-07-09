from openai import OpenAI

from src.config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL

client = OpenAI(api_key=LLM_API_KEY, base_url=LLM_BASE_URL)

def generate(message: str) -> str:
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages= message
    )
    return response.choices[0].message.content

# def generate(prompt: str) -> str:
#     # Placeholder for LLM generation logic
#     return f"AI收到你的问题: {prompt}"