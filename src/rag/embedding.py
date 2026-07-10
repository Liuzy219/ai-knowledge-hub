# from langchain_openai import OpenAIEmbeddings

# from src.config import (LLM_API_KEY, LLM_BASE_URL)

# embedding_model = OpenAIEmbeddings(
#     api_key = LLM_API_KEY,
#     base_url = LLM_BASE_URL)
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-zh-v1.5")

def embed_text(text: str):
    vector = model.encode(text)
    return vector.tolist()

def embed_texts(texts:list[str]):
    vectors = model.encode(texts)
    return vectors.tolist()