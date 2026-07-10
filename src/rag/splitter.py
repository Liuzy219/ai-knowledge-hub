from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.models.document import Chunk

def split_document(document):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=80,
        chunk_overlap=20
    )

    texts = splitter.split_text(document.content)

    chunks = []
 
    for index, text in enumerate(texts):

        chunks.append(
            Chunk(
                id=f"{document.id}_{index}",
                document_id=document.id,
                content=text,
                chunk_index=index
            )
        ) 
    return chunks


# def split_text(text: str):
#     splitter = RecursiveCharacterTextSplitter(
#         chunk_size=100,
#         chunk_overlap=20
#     )
    
#     chunks = splitter.split_text(text)

#     return chunks