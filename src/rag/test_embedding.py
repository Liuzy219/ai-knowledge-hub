from src.rag.embedding import embed_text

text = "Android 生命周期"

vector = embed_text(text)

print("向量长度:", len(vector))

print(vector[:10])  # 打印向量的前10个元素