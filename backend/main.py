from fastapi import FastAPI
from app.api.query import router as query_router

app = FastAPI(
    title="Engineering Interview Knowledge Assistant",
    description="""
A Retrieval-Augmented Generation (RAG) system for engineering interview preparation.

• Semantic retrieval using vector search  
• Endee-ready vector database abstraction  
• Grounded answers from curated documents  
""",
    version="1.0.0",
    swagger_ui_parameters={
        "defaultModelsExpandDepth": -1,  # hide schemas
        "defaultModelExpandDepth": 2,
        "docExpansion": "none",          # collapse endpoints
        "displayRequestDuration": True
    }
)

app.include_router(query_router)
