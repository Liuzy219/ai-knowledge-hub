import chromadb


client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection("android_docs")

def add_document(id: str, text: str, vector: list):
    collection.add(ids = [id], documents = [text], embeddings = [vector])

def search(vector: list, top_k=3):
    results = collection.query(query_embeddings = [vector], n_results = top_k)
    return results