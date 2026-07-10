# from dataclasses import dataclass, field

# @dataclass
# class Document:
#     id: str
#     content: str
#     source: str
#     metadata: dict = field(default_factory=dict)


# @dataclass
# class Chunk:
#     id: str
#     document_id: str
#     content: str
#     chunk_index: int
#     metadata: dict = field(default_factory=dict)
#     # embedding: list[float] | None = None