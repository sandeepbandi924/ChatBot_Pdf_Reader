# app/chat_utils.py

from euriai.langchain import create_chat_model
from typing import Optional

def get_chat_model(api_key: Optional[str] = None, model: str = None, temperature: float = None):
    """Initialize and return a chat model instance"""
    from app.config import EURI_API_KEY, MODEL, TEMPERATURE
    
    return create_chat_model(
        api_key=api_key or EURI_API_KEY,
        model=model or MODEL,
        temperature=temperature or TEMPERATURE
    )

def create_prompt(context: str, question: str) -> str:
    """Create a context-aware prompt for the chat model"""
    return f"""You are an intelligent document analysis assistant. Based on the provided document context, 
    answer the question accurately and concisely. If the information is not found in the context, 
    clearly state that you cannot answer based on the available information.

    Document Context:
    {context}

    Question: {question}

    Answer:"""

def ask_chat_model(chat_model, prompt: str) -> str:
    """Send a prompt to the chat model and return the response"""
    response = chat_model.invoke(prompt)
    return response.content