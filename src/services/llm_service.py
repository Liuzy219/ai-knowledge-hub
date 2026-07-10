from openai import OpenAI

from src.core.config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL

client = OpenAI(api_key=LLM_API_KEY, base_url=LLM_BASE_URL)

def generate(prompt_or_messages):
    if isinstance(prompt_or_messages, str):
        messages = [{
            "role": "user",
            "content": prompt_or_messages
        }]
    else:
        messages = prompt_or_messages

        
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages= messages
    )
    return response.choices[0].message.content

# def generate(prompt: str) -> str:
#     # Placeholder for LLM generation logic
#     return f"AI收到你的问题: {prompt}"