from src.rag.embedding import embed_text
# from src.rag.vector_store import add_document, search


from src.rag.vector_store import VectorStore

store = VectorStore()

store.add(ids=["1"],documents=["Android 是 Google 开发的移动操作系统"],embeddings=[0.1,0.2,0.3])

result = store.search([0.1,0.2,0.3])

print(result)
# text1 = """
# Android 四大组件包括 Activity、
# Service、
# BroadcastReceiver、
# ContentProvider。
# """

# vector1 = embed_text(text1)

# add_document("android001", text1, vector1)

# query = "Android有哪些核心组件？"

# query_vector = embed_text(query)

# result = search(query_vector)

# print(result)