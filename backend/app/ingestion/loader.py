# backend/app/ingestion/loader.py
from pathlib import Path
from typing import List

def load_documents(data_dir: str) -> List[str]:
    documents = []

    for file in Path(data_dir).glob("*"):
        if file.suffix in [".txt", ".md"]:
            with open(file, "r", encoding="utf-8") as f:
                documents.append(f.read())

    return documents
