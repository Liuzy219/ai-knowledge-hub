import chromadb

class VectorStore:

    def __init__(self):
        self.client = chromadb.PersistentClient(path="./chroma_db")
        self.collection = self.client.get_or_create_collection("knowledage")


    def add(self, ids, documents, embeddings, metadatas=None):
        self.collection.add(ids=ids, documents=documents, embeddings=embeddings, metadatas=metadatas)
    
    def search(self,embedding, top_k=3):
        return self.collection.query(query_embeddings=[embedding],n_results=top_k)

# def add_document(id: str, text: str, vector: list):
#     collection.add(ids = [id], documents = [text], embeddings = [vector])

# def search(vector: list, top_k=3):
#     results = collection.query(query_embeddings = [vector], n_results = top_k)
#     return results