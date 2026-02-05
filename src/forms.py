import streamlit as st
import random
import time

def render_clearance_form():
    with st.chat_message("assistant", avatar="🏛️"):
        # CANCEL BUTTON (Top Right logic)
        col_head, col_cancel = st.columns([0.8, 0.2])
        with col_head:
            st.markdown("### 📄 Application for Barangay Clearance")
        with col_cancel:
            if st.button("❌ Cancel", key="cancel_clearance"):
                st.session_state.form_active = None
                st.rerun()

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
                        time.sleep(1.5)
                        ref_no = f"CLR-{random.randint(2026000, 2026999)}"
                    
                    receipt_html = f"""
                        <div class="success-box">
                            <strong>APPLICATION RECEIVED</strong><br>
                            Your request has been forwarded to the Secretary.<br><br>
                            🆔 <strong>Ref No:</strong> {ref_no}<br>
                            📅 <strong>Pickup Date:</strong> {time.strftime("%B %d, %Y")}
                        </div>
                    """
                    st.session_state.messages.append({"role": "assistant", "content": receipt_html})
                    st.balloons()
                    st.session_state.form_active = None
                    st.rerun()

def render_indigency_form():
    with st.chat_message("assistant", avatar="🏛️"):
        col_head, col_cancel = st.columns([0.8, 0.2])
        with col_head:
            st.markdown("### 🏚️ Certificate of Indigency Request")
        with col_cancel:
            if st.button("❌ Cancel", key="cancel_indigency"):
                st.session_state.form_active = None
                st.rerun()

        with st.form("indigency_form"):
            applicant = st.text_input("Applicant Name")
            purpose = st.selectbox("Purpose", ["Scholarship", "Medical Assistance", "Financial Aid"])
            income_proof = st.checkbox("I certify that I have no regular income.")
            
            if st.form_submit_button("Request Certificate"):
                if applicant and income_proof:
                    with st.spinner("Validating status..."):
                        time.sleep(1.5)
                        ref_no = f"IND-{random.randint(5000, 9999)}"
                    
                    receipt_html = f"""
                        <div class="success-box">
                            <strong>REQUEST APPROVED</strong><br>
                            For: {purpose}<br>
                            🆔 <strong>Ref No:</strong> {ref_no}
                        </div>
                    """
                    st.session_state.messages.append({"role": "assistant", "content": receipt_html})
                    st.session_state.form_active = None
                    st.rerun()

def render_medical_form():
    with st.chat_message("assistant", avatar="🏛️"):
        col_head, col_cancel = st.columns([0.8, 0.2])
        with col_head:
            st.markdown("### 💊 Medical Assistance Request")
        with col_cancel:
            if st.button("❌ Cancel", key="cancel_medical"):
                st.session_state.form_active = None
                st.rerun()

        with st.form("medical_form"):
            patient = st.text_input("Patient Name")
            amount = st.number_input("Amount Needed (PHP)", min_value=0)
            
            if st.form_submit_button("Submit Request"):
                if patient:
                    with st.spinner("Forwarding to Health Committee..."):
                        time.sleep(1.5)
                        ref_no = f"MED-{random.randint(1000, 2000)}"
                    
                    receipt_html = f"""
                        <div class="success-box">
                            <strong>ASSISTANCE LOGGED</strong><br>
                            Forwarded to Health Office.<br>
                            🆔 <strong>Ref No:</strong> {ref_no}
                        </div>
                    """
                    st.session_state.messages.append({"role": "assistant", "content": receipt_html})
                    st.session_state.form_active = None
                    st.rerun()

def render_complaint_form():
    with st.chat_message("assistant", avatar="🏛️"):
        col_head, col_cancel = st.columns([0.8, 0.2])
        with col_head:
            st.markdown("### ⚖️ File a Complaint (Blotter)")
        with col_cancel:
            if st.button("❌ Cancel", key="cancel_complaint"):
                st.session_state.form_active = None
                st.rerun()

        with st.form("blotter_form"):
            complainant = st.text_input("Complainant")
            narrative = st.text_area("Narrative")
            
            if st.form_submit_button("File Complaint"):
                with st.spinner("Recording..."):
                    time.sleep(1.5)
                    case_no = f"CASE-{random.randint(100, 999)}"
                
                receipt_html = f"""
                    <div class="success-box">
                        <strong>INCIDENT RECORDED</strong><br>
                        Recorded in Barangay Blotter.<br>
                        📂 <strong>Case No:</strong> {case_no}
                    </div>
                """
                st.session_state.messages.append({"role": "assistant", "content": receipt_html})
                st.session_state.form_active = None
                st.rerun()

def render_track_tool():
    with st.chat_message("assistant", avatar="🏛️"):
        col_head, col_cancel = st.columns([0.8, 0.2])
        with col_head:
            st.markdown("### 🔍 Track Application Status")
        with col_cancel:
            if st.button("❌ Close", key="cancel_track"):
                st.session_state.form_active = None
                st.rerun()

        ref_input = st.text_input("Enter Reference Number")
        if st.button("Check Status"):
            status = random.choice(["Ready for Pickup ✅", "Under Review ⏳", "Pending ⚠️"])
            st.markdown(f"""
                <div class="status-box">
                    <strong>Ref:</strong> {ref_input}<br>
                    <strong>Status:</strong> <span style="color: #4CAF50; font-weight: bold;">{status}</span>
                </div>
            """, unsafe_allow_html=True)