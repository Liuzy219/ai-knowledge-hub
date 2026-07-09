from sqlalchemy.orm import Session
from src.models.chat_message import ChatMessage

class ChatRepository:
     
     def save_message(self, db: Session, session_id: str, role: str, content: str):
         message = ChatMessage(session_id=session_id, role=role, content=content)
         db.add(message)
         db.commit()
         db.refresh(message)
         return message
     
     def get_history(self, db: Session, session_id: str):
        return db.query(ChatMessage).filter(ChatMessage.session_id == session_id).order_by(ChatMessage.timestamp).all() 