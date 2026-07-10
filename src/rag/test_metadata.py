from src.rag.vector_store import VectorStore
store = VectorStore()

result = store.collection.get(
    ids=[
        "android_0",
        "android_1"
    ]
)

print(result)