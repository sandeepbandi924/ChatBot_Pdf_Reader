# app/ui.py

import streamlit as st
from typing import List
from datetime import datetime

def setup_page():
    """Configure the Streamlit page settings"""
    from app.config import APP_TITLE, APP_ICON, APP_DESCRIPTION
    
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon=APP_ICON,
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.markdown(f"""
    <div style="text-align: center; padding: 2rem 0;">
        <h1 style="color: #1f77b4; font-size: 3rem; margin-bottom: 0.5rem;">{APP_ICON} {APP_TITLE}</h1>
        <p style="font-size: 1.2rem; color: #666; margin-bottom: 2rem;">{APP_DESCRIPTION}</p>
    </div>
    """, unsafe_allow_html=True)

def pdf_uploader() -> List:
    """Create a file uploader for PDF documents"""
    return st.file_uploader(
        'Upload PDF files', 
        type='pdf', 
        accept_multiple_files=True,
        help="Upload one or more PDF documents for analysis"
    )

def display_chat_message(role: str, content: str, timestamp: str = None):
    """Display a chat message with styling"""
    with st.chat_message(role):
        st.markdown(content)
        if timestamp:
            st.caption(timestamp)

def apply_custom_css():
    """Apply custom CSS styling"""
    st.markdown("""
    <style>
        .chat-message {
            padding: 1rem;
            border-radius: 0.5rem;
            margin-bottom: 1rem;
            display: flex;
            flex-direction: column;
        }
        .chat-message.user {
            background-color: #1f77b4;
            color: white;
        }
        .chat-message.assistant {
            background-color: #f0f2f6;
            color: black;
        }
        .stButton > button {
            background-color: #1f77b4;
            color: white;
        }
        .upload-section {
            background-color: #f8f9fa;
            padding: 1rem;
            border-radius: 0.5rem;
        }
    </style>
    """, unsafe_allow_html=True)