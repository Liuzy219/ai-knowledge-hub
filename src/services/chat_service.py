from src.repositories.chat_repository import ChatRepository
from src.database import get_db
from src.utils.message_converter import to_openai_message

from src.services.llm_service import generate


repository = ChatRepository()


def chat(session_id: str, message: str) -> str:

    with get_db() as db:
        repository.save_message(db, session_id, "user", message)
        history = repository.get_history(db, session_id)
        messages = to_openai_message(history)
        answer = generate(messages)
        repository.save_message(db, session_id, "assistant", answer)

        return answer

    # memory_store.add_message(session_id, "user", message)

    # messages = memory_store.get_history(session_id)

    # print("Current conversation history:", messages)

    # answer = generate(messages)

    # memory_store.add_message(session_id, "assistant", answer)

    # return answer

#     prompt = f"""
# 你是一名专业AI助手。

# 用户的问题：
# {message}

# 请给出专业、详细的回答。
# """

#     return generate(prompt)
