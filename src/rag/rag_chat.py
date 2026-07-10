# from src.rag.retriever import Retriever
# from src.services.llm_service import generate
# from src.prompts.rag_prompt import RAG_PROMPT

# class RAGChat:
#     def __init__(self):
#         self.retriever = Retriever()

#     def chat(self, question: str):

#         chunks = self.retriever.retrieve(question)

#         context = "\n\n".join(
#             chunk.content 
#             for chunk in chunks
#             )
        
#         prompt =  RAG_PROMPT.format(
#             context = context,
#             question = question
#         )
#         return generate(prompt)
