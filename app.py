import streamlit as st
import os
import time

# Import your highly trained agents
import visual_agent
import audio_agent
import text_agent
from google import genai

client = genai.Client()

# --- 1. PAGE CONFIGURATION & METADATA ---
st.set_page_config(
    page_title="Smart Garage AI", 
    page_icon="⚙️", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

# --- 2. PREMIUM CSS STYLING ---
st.markdown("""
    <style>
    /* Background Image with dark overlay */
    .stApp {
        background-image: linear-gradient(rgba(14, 17, 23, 0.85), rgba(14, 17, 23, 0.85)), url("https://images.unsplash.com/photo-1530046339160-ce3e530c7d2f?q=80&w=2070&auto=format&fit=crop");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    /* Main header typography */
    .main-header { font-size: 3.5rem; font-weight: 800; color: #42A5F5; margin-bottom: 0px; padding-bottom: 0px; text-shadow: 2px 2px 4px rgba(0,0,0,0.8);}
    .sub-header { font-size: 1.2rem; color: #E0E0E0; margin-top: 0px; margin-bottom: 30px; text-shadow: 1px 1px 2px rgba(0,0,0,0.8); }
    
    /* Solid White Upload Boxes */
    div[data-testid="stFileUploader"] {
        background-color: #FFFFFF !important; 
        border: 2px dashed #42A5F5 !important; 
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.8);
    }
    
    /* Force text inside the white box to be dark so it's readable */
    div[data-testid="stFileUploader"] section * {
        color: #121212 !important; 
    }
    
    /* Keep the inner dropzone transparent */
    div[data-testid="stFileUploadDropzone"] {
        background: transparent !important;
    }
    
    /* Style the final output box */
    .diagnostic-box {
        background-color: rgba(14, 17, 23, 0.95);
        border-left: 5px solid #42A5F5;
        padding: 25px;
        border-radius: 10px;
        margin-top: 20px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.9);
    }
    
    /* Style the sidebar to match */
    [data-testid="stSidebar"] {
        background-color: rgba(14, 17, 23, 0.95) !important;
        border-right: 1px solid rgba(255,255,255,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# --- 3. SIDEBAR DASHBOARD ---
with st.sidebar:
    st.title("⚙️ System Core")
    st.markdown("---")
    st.subheader("Agent Status")
    st.success("🟢 The Viewer (Vision Engine) - Online")
    st.success("🟢 The Listener (Acoustic AI) - Online")
    st.success("🟢 The Reader (NLP Matrix) - Online")
    st.success("🟢 The Manager (Synthesis) - Online")
    st.markdown("---")
    st.info("⏱️ API Rate Limiting: Enforced (10s delay between subsystem calls to prevent server overload).")

# --- 4. MAIN INTERFACE ---
st.markdown('<p class="main-header">Smart Garage Diagnostic AI</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Upload sensor telemetry to initiate the multi-modal diagnostic fusion sequence.</p>', unsafe_allow_html=True)

# Create three columns for the drag-and-drop uploaders
col1, col2, col3 = st.columns(3)

# FIX: Added custom HTML headers with bright, aligned colors and strong drop shadows!
with col1:
    st.markdown('<h3 style="color: #42A5F5; text-shadow: 2px 2px 4px #000000; margin-bottom: 10px;">👁️ Visual Telemetry</h3>', unsafe_allow_html=True)
    uploaded_visual = st.file_uploader("Upload Component Image", type=["jpg", "jpeg", "png"])

with col2:
    st.markdown('<h3 style="color: #66BB6A; text-shadow: 2px 2px 4px #000000; margin-bottom: 10px;">👂 Acoustic Sensor</h3>', unsafe_allow_html=True)
    uploaded_audio = st.file_uploader("Upload Audio Signature", type=["wav", "mp3", "m4a"])

with col3:
    st.markdown('<h3 style="color: #FFA726; text-shadow: 2px 2px 4px #000000; margin-bottom: 10px;">📖 Technical Blueprint</h3>', unsafe_allow_html=True)
    uploaded_pdf = st.file_uploader("Upload Manufacturer PDF", type=["pdf"])

st.markdown("<br>", unsafe_allow_html=True)

# --- 5. THE EXECUTION ENGINE ---
if st.button(" RUN DIAGNOSTICS", use_container_width=True, type="primary"):
    if uploaded_visual and uploaded_audio and uploaded_pdf:
        
        with open("broken_gear.jpg", "wb") as f: f.write(uploaded_visual.read())
        with open("grinding.wav", "wb") as f: f.write(uploaded_audio.read())
        with open("manual.pdf", "wb") as f: f.write(uploaded_pdf.read())

        with st.status("Booting Diagnostic Sequence...", expanded=True) as status:
            
            st.write("👁️ The Viewer is scanning the visual telemetry...")
            vision_report = visual_agent.analyze_machine_image("broken_gear.jpg")
            st.write("✅ Visual analysis locked. Engaging safety pause (10s)...")
            time.sleep(10)
            
            st.write("👂 The Listener is processing the acoustic signature...")
            audio_report = audio_agent.analyze_machine_audio("grinding.wav")
            st.write("✅ Acoustic analysis locked. Engaging safety pause (10s)...")
            time.sleep(10)
            
            st.write("📖 The Reader is querying the technical blueprint...")
            search_query = "gear failure, friction limits, and tension recalibration"
            manual_report = text_agent.search_manual("manual.pdf", search_query)
            st.write("✅ Constraints extracted. Engaging safety pause (10s)...")
            time.sleep(10)
            
            st.write("🧠 The Manager is fusing the multimodal data...")
            synthesis_prompt = f"""
            You are the Master AI Mechanic. Combine these findings:
            --- VISUAL ANALYSIS --- \n{vision_report}\n
            --- AUDIO ANALYSIS --- \n{audio_report}\n
            --- TECHNICAL MANUAL --- \n{manual_report}\n
            Output a highly structured, step-by-step repair guide explaining the failure and exactly how to fix it using the manual's constraints. Use Markdown to make it highly readable.
            """
            
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=synthesis_prompt
            )
            
            status.update(label="Diagnostic Sequence Complete!", state="complete", expanded=False)
            
        # --- 6. DISPLAYING THE RESULTS ---
        st.divider()
        st.subheader("📋 Official Master Repair Guide")
        
        st.markdown('<div class="diagnostic-box">', unsafe_allow_html=True)
        st.markdown(response.text)
        st.markdown('</div>', unsafe_allow_html=True)
        
        os.remove("broken_gear.jpg")
        os.remove("grinding.wav")
        os.remove("manual.pdf")
            
    else:
        st.error("⚠️ SYSTEM HALT: All three telemetry files (Image, Audio, and PDF) are required to initiate sequence.")