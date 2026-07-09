import os
from typing import List, Dict
class MemoryStore:
    def __init__(self):
        self.session: Dict[str,List[dict]] = {}

    def add_message(self, session_id: str, role: str, content: str):
        if session_id not in self.session:
            self.session[session_id] = []
        self.session[session_id].append({
            "role": role,
            "content": content
        })

    def get_history(self, session_id: str) -> List[dict]:
        return self.session.get(session_id, [])

memory_store = MemoryStore()

# history = []
# def add_message(role: str, content: str):
#     history.append({
#         "role": role,
#         "content": content
#     })

# def get_history():
#     return history