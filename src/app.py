import streamlit as st

# ==========================================
# 1. PAGE CONFIG (Must be the first command)
# ==========================================
st.set_page_config(
    page_title="BayanBot | Digital Desk",
    page_icon="🏛️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Import modules
from langchain_core.messages import HumanMessage, SystemMessage
import backend
import forms
import config
import styles  # <--- Imported your separate style file

# ==========================================
# 2. LOAD STYLES
# ==========================================
styles.load_css()  # <--- This replaces the huge CSS block

# ==========================================
# 3. SETUP & INIT
# ==========================================
API_KEY = config.setup_env()

if "form_active" not in st.session_state:
    st.session_state.form_active = None
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Magandang araw! Ako si BayanBot. Pumili ng serbisyo sa taas o magtanong sa chat."}]

try:
    vector_db, llm, model_name = backend.load_resources(API_KEY)
except Exception as e:
    st.error(f"⚠️ System Offline: {e}")
    st.stop()

# ==========================================
# 4. MAIN HEADER DISPLAY
# ==========================================
st.markdown("""
    <div class="gov-header">
        <h1>BayanBot Digital Desk</h1>
        <span class="gov-badge">Official Beta Prototype</span>
    </div>
""", unsafe_allow_html=True)

# ==========================================
# 5. SERVICE DASHBOARD (The "Pro" Grid)
# ==========================================
# Only show if no form is active
if st.session_state.form_active is None:
    # 3 Columns for a clean grid layout
    c1, c2, c3 = st.columns(3, gap="medium")
    
    with c1:
        if st.button("📄 Clearance", use_container_width=True): 
            st.session_state.form_active = "clearance"
            st.rerun()
        if st.button("⚖️ Complaint", use_container_width=True): 
            st.session_state.form_active = "complaint"
            st.rerun()

    with c2:
        if st.button("🏚️ Indigency", use_container_width=True): 
            st.session_state.form_active = "indigency"
            st.rerun()
        if st.button("🔍 Track Status", use_container_width=True): 
            st.session_state.form_active = "track"
            st.rerun()

    with c3:
        if st.button("💊 Medical", use_container_width=True): 
            st.session_state.form_active = "medical"
            st.rerun()
        if st.button("🔄 Reset Chat", use_container_width=True): 
            st.session_state.messages = []
            st.session_state.form_active = None
            st.rerun()

    st.markdown("---") # Subtle separator between Menu and Chat

# ==========================================
# 6. CHAT HISTORY
# ==========================================
chat_container = st.container()
with chat_container:
    for msg in st.session_state.messages:
        avatar = "🏛️" if msg["role"] == "assistant" else "👤"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"], unsafe_allow_html=True)

# ==========================================
# 7. LOGIC CONTROLLER (Forms)
# ==========================================
if st.session_state.form_active == "clearance":
    forms.render_clearance_form()
elif st.session_state.form_active == "indigency":
    forms.render_indigency_form()
elif st.session_state.form_active == "medical":
    forms.render_medical_form()
elif st.session_state.form_active == "complaint":
    forms.render_complaint_form()
elif st.session_state.form_active == "track":
    forms.render_track_tool()

# Main Chat Input (Only if no form is active)
if st.session_state.form_active is None:
    if prompt := st.chat_input("Type inquiry here..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)
        
        # Intent Detection
        p_low = prompt.lower()
        if "clearance" in p_low:
            st.session_state.form_active = "clearance"
            st.rerun()
        elif "indigency" in p_low:
            st.session_state.form_active = "indigency"
            st.rerun()
        elif "medical" in p_low or "hospital" in p_low:
            st.session_state.form_active = "medical"
            st.rerun()
        elif "complaint" in p_low or "blotter" in p_low:
            st.session_state.form_active = "complaint"
            st.rerun()
        else:
            # AI Response
            with st.chat_message("assistant", avatar="🏛️"):
                with st.spinner("Consulting records..."):
                    if vector_db:
                        docs = vector_db.similarity_search(prompt, k=4)
                        context_text = "\n\n".join([f"Source: {d.page_content}" for d in docs])
                    else:
                        context_text = "No database found."
                    
                    system_instruction = f"""
                    You are a helpful Barangay Desk Officer.
                    CONTEXT: {context_text}
                    USER QUERY: {prompt}
                    TASK: Answer helpfully based on context.
                    """
                    
                    messages = [SystemMessage(content=system_instruction), HumanMessage(content=prompt)]
                    response = llm.invoke(messages)
                    
                    st.markdown(response.content)
                    st.session_state.messages.append({"role": "assistant", "content": response.content})