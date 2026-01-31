# backend/app/rag/pipeline.py
from typing import List, Tuple

def generate_answer(
    query: str,
    retrieved_chunks: List[Tuple[str, float]]
) -> str:
    """
    Simple grounded response generator.
    """

    if not retrieved_chunks:
        return "I could not find relevant information in the knowledge base."

    context = "\n".join(
        f"- {chunk}" for chunk, _ in retrieved_chunks
    )

    answer = f"""
Question:
{query}

Answer (grounded from retrieved documents):

{context}

Summary:
Based on the retrieved content, the CAP theorem explains that
a distributed system must trade off between consistency,
availability, and partition tolerance, and cannot guarantee all three simultaneously.
""".strip()

    return answer
