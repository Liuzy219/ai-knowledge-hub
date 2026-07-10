from sentence_transformers import CrossEncoder

model = CrossEncoder(
    "BAAI/bge-reranker-base"
)

def rerank(query, chunks, top_k=10):

    pairs = []
  
    for chunk in chunks:
        pairs.append(
            [
                query,
                chunk.content
            ]
        )
    
    scores = model.predict(pairs)


    ranked = sorted(
        zip(chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return[
        item[0]
        for item in ranked[:top_k]
    ]