from src.services.rag_service import RAGChat

chat = RAGChat()

answer = chat.chat(
      "Android 四大组件是什么？"
)

print(answer)