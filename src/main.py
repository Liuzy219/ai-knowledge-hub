
# # from developer import get_developer_name
# # from developer import get_skill_count
# from developer_model import Developer
# from developer import get_developer_name, get_skill_count , introduce

# # developer : dict = {"name": "John Doe", "experience": 33, "skills": ["Android", "Java", "Kotlin"],"city": "Shanghai"}

# developer = Developer(name="John Doe", experience=33, skills=["Android", "Java", "Kotlin"], city="Shanghai")

# def main():

#     name = get_developer_name(developer)
    
#     count = get_skill_count(developer)

#     introduction = introduce(developer)

#     print(introduction)

# if __name__ == "__main__":
#     main()

from src.models.developer import Developer
from src.services.developer_services import introduce

from fastapi import FastAPI
from src.models.chat_model import ChatRequest
from src.services.chat_service import chat
from pydantic import BaseModel

class ChatRequestWithSession(BaseModel):
    session_id: str
    message: str

app = FastAPI()

@app.post("/introduce")
def introduce_developer(developer: Developer):
    return {"introduction": introduce(developer)}

@app.get("/")
def root():
    return {"message": "AI Engineer Journey Start"}


@app.post("/chat")
def chat_api(request: ChatRequestWithSession):
       answer = chat(request.session_id, request.message)
       return {"answer": answer}



