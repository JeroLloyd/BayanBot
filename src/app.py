import streamlit as st
import os
import random
import time
import google.generativeai as genai
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv("data/.env")

MY_GOOGLE_KEY = os.getenv("GOOGLE_API_KEY")

# 1. PAGE CONFIGURATION
st.set_page_config(
    page_title="BayanBot | Digital Services",
    page_icon="🏛️",
    layout="centered",
    initial_sidebar_state="expanded"
)

# 2. PROFESSIONAL CSS
st.markdown("""
    <style>
    /* Hiding Standard Elements */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Dark GovTech Theme */
    .stApp {background-color: #0e1117; color: #fafafa;}
    
    /* Custom Badge & Header */
    .gov-badge {
        background-color: #1f77b4; color: white; 
        padding: 4px 12px; border-radius: 12px; 
        font-size: 0.8rem; font-weight: bold;
    }
    
    /* Form Styling */
    div[data-testid="stForm"] {
        background-color: #1e2129;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #30363d;
    }
    
    /* Success Message Box */
    .success-box {
        padding: 15px;
        background-color: #0f3d0f;
        color: #72ff72;
        border-radius: 8px;
        border-left: 5px solid #00ff00;
        margin-top: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------------------
# INITIALIZATION & SETUP
# -------------------------------------------
if "form_active" not in st.session_state:
    st.session_state.form_active = None

@st.cache_resource
def get_valid_model_name(api_key):
    try:
        genai.configure(api_key=api_key)
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                if 'flash' in m.name: return m.name.replace("models/", "")
        return "gemini-1.5-flash"
    except:
        return "gemini-1.5-flash"

@st.cache_resource
def load_resources():
    # Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    
    # Vector DB
    try:
        db = FAISS.load_local("data/vector_db", embeddings, allow_dangerous_deserialization=True)
    except Exception:
        db = None
    
    # Gemini Logic
    if "PASTE_YOUR" in MY_GOOGLE_KEY:
        st.error("🚨 STOP: Paste your Google API Key in line 14!")
        st.stop()

    valid_model = get_valid_model_name(MY_GOOGLE_KEY)
    llm = ChatGoogleGenerativeAI(
        model=valid_model, 
        temperature=0.3, 
        google_api_key=MY_GOOGLE_KEY
    )
    
    return db, llm, valid_model

# Load Resources
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/9/99/Coat_of_arms_of_the_Philippines.svg", width=100)
    st.markdown("### **Barangay San Guillermo**")
    st.markdown("---")
    
    # Manual Service Buttons
    st.caption("Quick Services")
    if st.button("📝 Apply Clearance"):
        st.session_state.form_active = "clearance"
        st.rerun()
    if st.button("⚖️ File Complaint"):
        st.session_state.form_active = "complaint"
        st.rerun()
        
    st.markdown("---")
    if st.button("🔄 Reset System"):
        st.session_state.messages = []
        st.session_state.form_active = None
        st.rerun()

try:
    vector_db, llm, model_name = load_resources()
except Exception as e:
    st.error("System Offline")
    st.stop()

# -------------------------------------------
# MAIN HEADER
# -------------------------------------------
st.markdown("""
    <div style="text-align: center; border-bottom: 2px solid #1f77b4; padding-bottom: 20px; margin-bottom: 20px;">
        <h1>BayanBot Digital Desk</h1>
        <span class="gov-badge">Official Beta Prototype</span>
    </div>
""", unsafe_allow_html=True)

# -------------------------------------------
# CHAT LOGIC
# -------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Magandang araw! Ako si BayanBot. Maaari kayong mag-apply ng **Clearance**, mag-file ng **Reklamo**, o magtanong."}]

# Display Chat History
for msg in st.session_state.messages:
    avatar = "🏛️" if msg["role"] == "assistant" else "👤"
    st.chat_message(msg["role"], avatar=avatar).write(msg["content"])

# -------------------------------------------
# 📝 FORM RENDERER (The "Simulation" Engine)
# -------------------------------------------
if st.session_state.form_active == "clearance":
    with st.chat_message("assistant", avatar="🏛️"):
        st.markdown("### 📝 Application for Barangay Clearance")
        st.write("Please fill out the details below to proceed.")
        
        with st.form("clearance_form"):
            col1, col2 = st.columns(2)
            with col1:
                f_name = st.text_input("First Name")
                age = st.number_input("Age", min_value=18, max_value=100)
            with col2:
                l_name = st.text_input("Last Name")
                purpose = st.selectbox("Purpose", ["Employment", "Postal ID", "Bank Account", "Business Permit"])
            
            uploaded_id = st.file_uploader("Upload Valid ID (Image/PDF)", type=['png', 'jpg', 'pdf'])
            
            submit_btn = st.form_submit_button("✅ Submit Application")
            
            if submit_btn:
                if f_name and l_name:
                    # SIMULATE PROCESSING TIME
                    with st.spinner("Verifying residency records..."):
                        time.sleep(1.5) 
                        ref_no = f"CLR-{random.randint(2026000, 2026999)}"
                    
                    # SUCCESS MESSAGE
                    st.markdown(f"""
                        <div class="success-box">
                            <strong>SUCCESS! Application Received.</strong><br>
                            Your request has been forwarded to the Barangay Secretary.<br><br>
                            🆔 <strong>Reference Number:</strong> {ref_no}<br>
                            📅 <strong>Date:</strong> {time.strftime("%B %d, %Y")}
                        </div>
                    """, unsafe_allow_html=True)
                    st.balloons() # Visual celebration
                    st.session_state.form_active = None # Reset
                else:
                    st.error("Please fill in your name.")

elif st.session_state.form_active == "complaint":
    with st.chat_message("assistant", avatar="🏛️"):
        st.markdown("### ⚖️ File a Complaint (Blotter)")
        with st.form("blotter_form"):
            complainant = st.text_input("Complainant Name")
            respondent = st.text_input("Against Who? (Respondent)")
            incident_date = st.date_input("Date of Incident")
            details = st.text_area("Narrative of Incident")
            
            submit_blotter = st.form_submit_button("🚨 File Complaint")
            
            if submit_blotter:
                with st.spinner("Logging into Barangay Justice System..."):
                    time.sleep(2)
                    case_no = f"CASE-# {random.randint(100, 999)}"
                
                st.markdown(f"""
                    <div class="success-box">
                        <strong>OFFICIALLY LOGGED.</strong><br>
                        This incident has been recorded in the Barangay Blotter.<br><br>
                        📂 <strong>Case Number:</strong> {case_no}<br>
                        Please proceed to the Lupon Tagapamayapa office for the hearing schedule.
                    </div>
                """, unsafe_allow_html=True)
                st.session_state.form_active = None

# -------------------------------------------
# CHAT INPUT & INTENT DETECTION
# -------------------------------------------
# Only show chat input if no form is active (to focus user attention)
if st.session_state.form_active is None:
    if prompt := st.chat_input("Type inquiry here... (e.g., 'I want to apply for clearance')"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.chat_message("user", avatar="👤").write(prompt)
        
        # KEYWORD DETECTION (The "Smart" Trigger)
        prompt_lower = prompt.lower()
        
        # Trigger Clearance Form
        if "apply" in prompt_lower and ("clearance" in prompt_lower or "indigency" in prompt_lower):
            st.session_state.form_active = "clearance"
            st.rerun() # Refresh to show form
            
        # Trigger Complaint Form
        elif ("file" in prompt_lower and "complaint" in prompt_lower) or "blotter" in prompt_lower:
            st.session_state.form_active = "complaint"
            st.rerun() # Refresh to show form
            
        # Default RAG Response (If no form needed)
        else:
            with st.chat_message("assistant", avatar="🏛️"):
                with st.spinner("Consulting records..."):
                    docs = vector_db.similarity_search(prompt, k=4)
                    context_text = "\n\n".join([f"Source: {d.page_content}" for d in docs])
                    
                    system_instruction = f"""
                    You are a Barangay Desk Officer.
                    CONTEXT: {context_text}
                    USER QUERY: {prompt}
                    TASK: Answer helpfully based on context. 
                    If they ask for a form (clearance/complaint) tell them to type "Apply for Clearance" or "File Complaint".
                    """
                    
                    messages = [SystemMessage(content=system_instruction), HumanMessage(content=prompt)]
                    response = llm.invoke(messages)
                    
                    st.write(response.content)
                    st.session_state.messages.append({"role": "assistant", "content": response.content})