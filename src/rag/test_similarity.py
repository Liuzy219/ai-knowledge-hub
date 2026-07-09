from src.rag.embedding import embed_text
from sklearn.metrics.pairwise import cosine_similarity

text1 = "Android 使用 Kotlin 开发"

text2 = "Kotlin 是 Android 推荐语言"

text3 = "今天上海天气很好"

v1 = embed_text(text1)
v2 = embed_text(text2)
v3 = embed_text(text3)

print("Android相似度:", cosine_similarity([v1], [v2])[0][0])
print("天气相似度:", cosine_similarity([v1], [v3])[0][0])  


