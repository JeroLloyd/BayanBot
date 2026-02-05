import streamlit as st

def load_css():
    st.markdown("""
        <style>
        /* =============================================
           1. RESET & BASICS
           ============================================= */
        [data-testid="stSidebar"] {display: none;}
        #MainMenu, header, footer {visibility: hidden;}
        
        .stApp {
            background-color: #0b0d11; /* Deepest Dark Blue/Black */
            color: #e0e0e0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        /* =============================================
           2. HEADER DESIGN (Enterprise/GovTech)
           ============================================= */
        .gov-header {
            text-align: center; 
            margin-bottom: 40px;
            padding-bottom: 20px;
            border-bottom: 1px solid #1f2937;
        }
        
        .gov-header h1 {
            font-size: 2.2rem;
            font-weight: 700;
            /* Gradient Text Effect */
            background: -webkit-linear-gradient(left, #4f8bf9, #88c0fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 5px;
        }
        
        .gov-badge {
            background-color: #1e3a8a; 
            color: #bfdbfe; 
            padding: 5px 15px; 
            border-radius: 20px; 
            font-size: 0.75rem; 
            font-weight: 600;
            letter-spacing: 1px;
            text-transform: uppercase;
        }

        /* =============================================
           3. SERVICE TILES (Custom Buttons)
           ============================================= */
        /* Targets the first button inside a stButton container */
        div.stButton > button:first-child {
            width: 100%;
            height: 70px; /* Taller, clickable area */
            background-color: #161b22; /* Card Background */
            color: #ffffff;
            font-size: 16px;
            font-weight: 500;
            border: 1px solid #30363d;
            border-radius: 12px;
            transition: all 0.2s ease-in-out;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        }

        /* Hover Effect: Lift and Blue Border */
        div.stButton > button:first-child:hover {
            border-color: #3b82f6; /* Bright Blue */
            transform: translateY(-3px);
            background-color: #1c2128;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.5);
        }

        /* Active/Click Effect */
        div.stButton > button:first-child:active {
            transform: translateY(1px);
            background-color: #1f2937;
        }

        /* =============================================
           4. CHAT BUBBLES
           ============================================= */
        .stChatMessage {
            background-color: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 10px;
        }
        
        /* =============================================
           5. FORM & ALERT ELEMENTS
           ============================================= */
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
        
        /* Status Tracking Box */
        .status-box {
            padding: 15px;
            background-color: #2b303b;
            border: 1px solid #4a4a4a;
            border-radius: 8px;
            margin-top: 10px;
        }
        </style>
    """, unsafe_allow_html=True)