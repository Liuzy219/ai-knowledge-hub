from pathlib import Path

def load_text_file(path: str):
    file = Path(path)
    content = file.read_text(encoding="utf-8")
    return content