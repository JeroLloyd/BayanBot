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

# ==========================================
# 1. SETUP & CONFIGURATION
# ==========================================
load_dotenv(".env") 
MY_GOOGLE_KEY = os.getenv("GOOGLE_API_KEY")

st.set_page_config(
    page_title="BayanBot | Digital Services",
    page_icon="🏛️",
    layout="centered",
    initial_sidebar_state="expanded"
)

# 2. PROFESSIONAL GOVTECH CSS
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp {background-color: #0e1117; color: #fafafa;}
    .gov-badge {
        background-color: #1f77b4; color: white; 
        padding: 4px 12px; border-radius: 12px; 
        font-size: 0.8rem; font-weight: bold;
    }
    div[data-testid="stForm"] {
        background-color: #1e2129;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #30363d;
    }
    .success-box {
        padding: 15px;
        background-color: #0f3d0f;
        color: #72ff72;
        border-radius: 8px;
        border-left: 5px solid #00ff00;
        margin-top: 10px;
    }
    .status-box {
        padding: 15px;
        background-color: #2b303b;
        border: 1px solid #4a4a4a;
        border-radius: 8px;
        margin-top: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------------------
# INITIALIZATION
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
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    try:
        db = FAISS.load_local("data/vector_db", embeddings, allow_dangerous_deserialization=True)
    except Exception:
        db = None
    
    if not MY_GOOGLE_KEY:
        st.error("🚨 STOP: API Key not found in data/.env!")
        st.stop()

    valid_model = get_valid_model_name(MY_GOOGLE_KEY)
    llm = ChatGoogleGenerativeAI(model=valid_model, temperature=0.3, google_api_key=MY_GOOGLE_KEY)
    return db, llm, valid_model

# -------------------------------------------
# SIDEBAR NAVIGATION
# -------------------------------------------
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/9/99/Coat_of_arms_of_the_Philippines.svg", width=100)
    st.markdown("### **Barangay San Guillermo**")
    st.markdown("---")
    
    st.caption("Admin Services")
    if st.button("📄 Clearance / Residency"):
        st.session_state.form_active = "clearance"
        st.rerun()
    if st.button("🏚️ Indigency Certificate"):
        st.session_state.form_active = "indigency"
        st.rerun()

    st.caption("Social Services")
    if st.button("💊 Medical Assistance"):
        st.session_state.form_active = "medical"
        st.rerun()

    st.caption("Law & Order")
    if st.button("⚖️ File Complaint"):
        st.session_state.form_active = "complaint"
        st.rerun()
        
    st.markdown("---")
    st.caption("Tools")
    if st.button("🔍 Track Status"):
        st.session_state.form_active = "track"
        st.rerun()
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
# CHAT HISTORY
# -------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Magandang araw! Ako si BayanBot. Maaari kayong mag-apply ng **Clearance**, **Indigency**, **Medical Assistance**, o mag-file ng **Reklamo**."}]

for msg in st.session_state.messages:
    avatar = "🏛️" if msg["role"] == "assistant" else "👤"
    st.chat_message(msg["role"], avatar=avatar).write(msg["content"])

# -------------------------------------------
# 📝 DIGITAL FORMS ENGINE
# -------------------------------------------

# 1. BARANGAY CLEARANCE FORM
if st.session_state.form_active == "clearance":
    with st.chat_message("assistant", avatar="🏛️"):
        st.markdown("### 📄 Application for Barangay Clearance")
        st.info("Purpose: Employment, Postal ID, Business Permit, School Requirement")
        with st.form("clearance_form"):
            col1, col2 = st.columns(2)
            with col1:
                f_name = st.text_input("First Name")
                ctc = st.text_input("Cedula No. (Optional)")
            with col2:
                l_name = st.text_input("Last Name")
                purpose = st.selectbox("Purpose", ["Employment", "Postal ID", "Bank Account", "Business Permit"])
            
            uploaded_id = st.file_uploader("Upload Valid ID", type=['png', 'jpg', 'pdf'])
            
            if st.form_submit_button("Submit Application"):
                if f_name and l_name:
                    with st.spinner("Checking residency records..."):
                        time.sleep(2)
                        ref_no = f"CLR-{random.randint(2026000, 2026999)}"
                    st.markdown(f"""
                        <div class="success-box">
                            <strong>APPLICATION RECEIVED</strong><br>
                            🆔 <strong>Ref No:</strong> {ref_no}<br>
                            📅 <strong>Pickup Date:</strong> {time.strftime("%B %d, %Y")}
                        </div>
                    """, unsafe_allow_html=True)
                    st.balloons()
                    st.session_state.form_active = None

# 2. INDIGENCY FORM
elif st.session_state.form_active == "indigency":
    with st.chat_message("assistant", avatar="🏛️"):
        st.markdown("### 🏚️ Certificate of Indigency Request")
        st.info("For: Scholarships, Medical Assistance, Social Programs (4Ps)")
        with st.form("indigency_form"):
            applicant = st.text_input("Applicant Name")
            purpose = st.selectbox("Purpose", ["Scholarship / Education", "Medical Assistance", "Financial Aid", "Legal Assistance"])
            income_proof = st.checkbox("I certify that I have no regular income / proof of low income.")
            
            if st.form_submit_button("Request Certificate"):
                if applicant and income_proof:
                    with st.spinner("Validating indigency status..."):
                        time.sleep(1.5)
                        ref_no = f"IND-{random.randint(5000, 9999)}"
                    st.markdown(f"""
                        <div class="success-box">
                            <strong>REQUEST APPROVED FOR PROCESSING</strong><br>
                            🆔 <strong>Ref No:</strong> {ref_no}<br>
                            Please proceed to the DSWD / Barangay Desk for interview.
                        </div>
                    """, unsafe_allow_html=True)
                    st.session_state.form_active = None

# 3. MEDICAL ASSISTANCE FORM
elif st.session_state.form_active == "medical":
    with st.chat_message("assistant", avatar="🏛️"):
        st.markdown("### 💊 Medical Assistance Request")
        st.info("Requirements: Medical Abstract / Hospital Bill")
        with st.form("medical_form"):
            patient = st.text_input("Patient Name")
            hospital = st.text_input("Hospital / Clinic")
            amount_needed = st.number_input("Estimated Amount Needed (PHP)", min_value=0)
            uploaded_bill = st.file_uploader("Upload Medical Abstract/Bill", type=['png', 'pdf'])
            
            if st.form_submit_button("Submit Request"):
                if patient:
                    with st.spinner("Forwarding to Health Committee..."):
                        time.sleep(2)
                        ref_no = f"MED-{random.randint(1000, 2000)}"
                    st.markdown(f"""
                        <div class="success-box">
                            <strong>ASSISTANCE LOGGED</strong><br>
                            Your request has been forwarded to the Health Committee.<br>
                            🆔 <strong>Ref No:</strong> {ref_no}<br>
                            Wait for a call from our Barangay Health Worker.
                        </div>
                    """, unsafe_allow_html=True)
                    st.session_state.form_active = None

# 4. COMPLAINT / BLOTTER FORM
elif st.session_state.form_active == "complaint":
    with st.chat_message("assistant", avatar="🏛️"):
        st.markdown("### ⚖️ File a Complaint (Blotter)")
        with st.form("blotter_form"):
            complainant = st.text_input("Complainant")
            respondent = st.text_input("Respondent (Against Who?)")
            narrative = st.text_area("Narrative of Incident")
            
            if st.form_submit_button("File Complaint"):
                with st.spinner("Recording in Barangay Blotter..."):
                    time.sleep(2)
                    case_no = f"CASE-{random.randint(100, 999)}"
                st.markdown(f"""
                    <div class="success-box">
                        <strong>INCIDENT RECORDED</strong><br>
                        📂 <strong>Case No:</strong> {case_no}<br>
                        Schedule of Mediation: {time.strftime("%A, %B %d")} @ 10:00 AM
                    </div>
                """, unsafe_allow_html=True)
                st.session_state.form_active = None

# 5. TRACK STATUS TOOL
elif st.session_state.form_active == "track":
    with st.chat_message("assistant", avatar="🏛️"):
        st.markdown("### 🔍 Track Application Status")
        ref_input = st.text_input("Enter Reference Number (e.g., CLR-2026123)")
        if st.button("Check Status"):
            with st.spinner("Searching database..."):
                time.sleep(1)
                statuses = ["Ready for Pickup ✅", "Under Review ⏳", "For Signature ✍️", "Pending Requirements ⚠️"]
                random_status = random.choice(statuses)
            st.markdown(f"""
                <div class="status-box">
                    <strong>Ref:</strong> {ref_input}<br>
                    <strong>Status:</strong> <span style="color: #4CAF50; font-weight: bold;">{random_status}</span>
                </div>
            """, unsafe_allow_html=True)

# -------------------------------------------
# CHAT INPUT & INTENT DETECTION
# -------------------------------------------
if st.session_state.form_active is None:
    if prompt := st.chat_input("Type inquiry here... (e.g., 'help for hospital bill')"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.chat_message("user", avatar="👤").write(prompt)
        
        # SMART INTENT DETECTION
        p_low = prompt.lower()
        
        if "clearance" in p_low or "residency" in p_low:
            st.session_state.form_active = "clearance"
            st.rerun()
        elif "indigency" in p_low or "scholarship" in p_low or "4ps" in p_low:
            st.session_state.form_active = "indigency"
            st.rerun()
        elif "medical" in p_low or "hospital" in p_low or "medicine" in p_low or "sakit" in p_low:
            st.session_state.form_active = "medical"
            st.rerun()
        elif "complaint" in p_low or "blotter" in p_low or "away" in p_low or "fight" in p_low:
            st.session_state.form_active = "complaint"
            st.rerun()
        elif "status" in p_low or "check" in p_low or "track" in p_low:
            st.session_state.form_active = "track"
            st.rerun()
        else:
            # Default RAG Response
            with st.chat_message("assistant", avatar="🏛️"):
                with st.spinner("Consulting records..."):
                    docs = vector_db.similarity_search(prompt, k=4)
                    context_text = "\n\n".join([f"Source: {d.page_content}" for d in docs])
                    
                    system_instruction = f"""
                    You are a Barangay Desk Officer.
                    CONTEXT: {context_text}
                    USER QUERY: {prompt}
                    TASK: Answer helpfully based on context.
                    If the user needs a service, tell them to click the buttons or type "Apply for [Service]".
                    """
                    
                    messages = [SystemMessage(content=system_instruction), HumanMessage(content=prompt)]
                    response = llm.invoke(messages)
                    
                    st.write(response.content)
                    st.session_state.messages.append({"role": "assistant", "content": response.content})