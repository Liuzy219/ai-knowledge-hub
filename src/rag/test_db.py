from src.rag.vector_store import VectorStore


store = VectorStore()

result = store.collection.get()

print("数量:")
print(len(result["ids"]))

print(result["ids"])