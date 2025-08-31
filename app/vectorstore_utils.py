# app/vectorstore_utils.py

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from typing import List
from app.config import EMBEDDING_MODEL, TOP_K_RESULTS

def create_faiss_index(texts: List[str]):
    """Create a FAISS index from the provided texts"""
    try:
        embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
        return FAISS.from_texts(texts, embeddings)
    except Exception as e:
        raise Exception(f"Error creating FAISS index: {str(e)}")

def retrieve_relevant_docs(vectorstore, query: str, k: int = TOP_K_RESULTS):
    """Retrieve the most relevant documents for a given query"""
    try:
        docs = vectorstore.similarity_search(query, k=k)
        return docs
    except Exception as e:
        raise Exception(f"Error retrieving documents: {str(e)}")