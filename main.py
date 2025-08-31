# main.py

import streamlit as st
import time
from app.ui import setup_page, pdf_uploader, display_chat_message, apply_custom_css
from app.pdf_utils import extract_text_from_pdf, split_text
from app.vectorstore_utils import create_faiss_index, retrieve_relevant_docs
from app.chat_utils import get_chat_model, create_prompt, ask_chat_model
from app.config import EURI_API_KEY

def main():
    # Initialize session state
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "vectorstore" not in st.session_state:
        st.session_state.vectorstore = None
    if "chat_model" not in st.session_state:
        st.session_state.chat_model = None

    # Setup UI
    setup_page()
    apply_custom_css()

    # Sidebar for document upload
    with st.sidebar:
        st.markdown("### 📁 Document Upload")
        st.markdown("Upload your documents to start analyzing!")
        
        uploaded_files = pdf_uploader()
        
        if uploaded_files:
            st.success(f"📄 {len(uploaded_files)} document(s) uploaded")
            
            if st.button("🚀 Process Documents", type="primary"):
                with st.spinner("Processing your documents..."):
                    try:
                        # Extract and process text from PDFs
                        all_texts = []
                        for file in uploaded_files:
                            text = extract_text_from_pdf(file)
                            chunks = split_text(text)
                            all_texts.extend(chunks)
                        
                        # Create vector store
                        vectorstore = create_faiss_index(all_texts)
                        st.session_state.vectorstore = vectorstore
                        
                        # Initialize chat model
                        chat_model = get_chat_model(EURI_API_KEY)
                        st.session_state.chat_model = chat_model
                        
                        st.success("✅ Documents processed successfully!")
                        st.balloons()
                    except Exception as e:
                        st.error(f"Error processing documents: {str(e)}")

    # Main chat interface
    st.markdown("### 💬 Chat with Your Documents")

    # Display chat history
    for message in st.session_state.messages:
        display_chat_message(
            message["role"],
            message["content"],
            message["timestamp"]
        )

    # Chat input
    if prompt := st.chat_input("Ask about your documents..."):
        timestamp = time.strftime("%H:%M")
        
        # Add user message
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
            "timestamp": timestamp
        })
        display_chat_message("user", prompt, timestamp)

        # Generate response
        if st.session_state.vectorstore and st.session_state.chat_model:
            with st.chat_message("assistant"):
                with st.spinner("🔍 Analyzing documents..."):
                    try:
                        # Retrieve relevant content
                        relevant_docs = retrieve_relevant_docs(st.session_state.vectorstore, prompt)
                        context = "\n\n".join([doc.page_content for doc in relevant_docs])
                        
                        # Generate response
                        full_prompt = create_prompt(context, prompt)
                        response = ask_chat_model(st.session_state.chat_model, full_prompt)
                        
                        st.markdown(response)
                        st.caption(timestamp)
                        
                        # Add assistant message to history
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": response,
                            "timestamp": timestamp
                        })
                    except Exception as e:
                        st.error(f"Error generating response: {str(e)}")
        else:
            with st.chat_message("assistant"):
                st.error("⚠️ Please upload and process documents first!")
                st.caption(timestamp)

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.9rem;">
        <p>🤖 Powered by Euri AI & LangChain | 📚 Document Intelligence</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()