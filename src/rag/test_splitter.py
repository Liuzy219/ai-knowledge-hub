from src.rag.loader import load_text_file
from src.rag.splitter import split_text

content = load_text_file("knowledge/android.txt")

chunks = split_text(content)

for index, chunk in enumerate(chunks):
    print(f"\n--- chunk{index} ---")    
    print(chunk)   