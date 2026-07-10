from pathlib import Path

from src.models.document import Document

def load_text(path: str):
    file = Path(path)

    text = file.read_text(encoding="utf-8")

    return Document(id=file.stem,content=text,source=file.name)

# def load_text_file(path: str):
#     file = Path(path)
#     content = file.read_text(encoding="utf-8")
#     return content