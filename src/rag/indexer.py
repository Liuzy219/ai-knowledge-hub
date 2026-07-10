from src.rag.loader import load_text
from src.rag.embedding import embed_texts
from src.rag.vector_store import VectorStore
from src.rag.splitter import split_document

class Indexer:

    def __init__(self):
        self.vector_store = VectorStore()

    def index(self, path: str):
         
         document = load_text(path)

         chunks = split_document(document)


         texts = [
             chunk.content
             for chunk in chunks
         ]

         vectors = embed_texts(texts)

         ids = [
             chunk.id
             for chunk in chunks
         ]
         metadatas = [
            {
                "source": document.source,
                "document_id": document.id,
                "chunk_index": chunk.chunk_index
            }
            for chunk in chunks
        ]

         self.vector_store.add(ids = ids, documents = texts, embeddings = vectors,  metadatas = metadatas)
        
         return {
            "document": document.id,
            "chunks": len(chunks)
         }