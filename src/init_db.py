from src.database import Base, engine
from src.models.chat_message import ChatMessage

Base.metadata.create_all(bind=engine)
print("Database initialized.")