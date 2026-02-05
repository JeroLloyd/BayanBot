import streamlit as st
import google.generativeai as genai
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI

@st.cache_resource
def get_valid_model_name(api_key):
    """Auto-detects the best available Gemini model."""
    try:
        genai.configure(api_key=api_key)
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                if 'flash' in m.name: return m.name.replace("models/", "")
        return "gemini-1.5-flash"
    except:
        return "gemini-1.5-flash"

@st.cache_resource
def load_resources(api_key):
    """Loads the AI Brain and Knowledge Base."""
    # 1. Load Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    
    # 2. Load Vector DB
    try:
        db = FAISS.load_local("data/vector_db", embeddings, allow_dangerous_deserialization=True)
    except Exception:
        db = None
    
    # 3. Load Gemini
    valid_model = get_valid_model_name(api_key)
    llm = ChatGoogleGenerativeAI(
        model=valid_model, 
        temperature=0.3, 
        google_api_key=api_key
    )
    
    return db, llm, valid_model