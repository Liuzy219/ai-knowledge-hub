from src.rag.embedding import embed_text
from src.rag.vector_store import VectorStore
from src.models.document import Chunk
from src.rag.reranker import rerank


class Retriever:

   

    def __init__(self):
        self.vector_store = VectorStore()

    def retrieve(self, query: str, top_k=10):
        vector = embed_text(query)
        chunks = []
        result = self.vector_store.search(embedding=vector, top_k=top_k)
        for i, text in enumerate(result["documents"][0]):
            chunks.append(
                Chunk(
                    id=result["ids"][0][i],
                    document_id=result["metadatas"][0][i]["document_id"],
                    content=text,
                    chunk_index=result["metadatas"][0][i]["chunk_index"],
                    metadata=result["metadatas"][0][i]
                )
            )
       
        return rerank(query, chunks,
            top_k=top_k)

    