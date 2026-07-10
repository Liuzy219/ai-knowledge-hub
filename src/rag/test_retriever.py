from src.rag.retriever import Retriever

retriever = Retriever()

chunks = retriever.retrieve("Android四大组件是什么?")

for chunk in chunks:
    print("----------------")
    print(chunk.content)
    print(chunk.metadata)