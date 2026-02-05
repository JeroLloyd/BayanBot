import streamlit as st
import os
from dotenv import load_dotenv

def setup_env():
    # Load environment variables from data folder
    load_dotenv(".env")
    
    # Validation
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        st.error("🚨 CRITICAL ERROR: API Key not found in data/.env")
        st.stop()
    return api_key

def setup_page():
    st.set_page_config(
        page_title="BayanBot | Digital Services",
        page_icon="🏛️",
        layout="centered",
        initial_sidebar_state="expanded"
    )