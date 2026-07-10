from src.rag.indexer import Indexer

indexer = Indexer()

result = indexer.index(
    "knowledge/android.txt"
)

print(result)