import streamlit as st
import os
import sys

from app.utils import load_css, render_header, save_to_history, get_recent_files
from app.tabs import sampling_tab, fft_tab, denoise_tab
import soundfile as sf
import numpy as np

st.set_page_config(
    page_title="DSP Processor App",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

# Enhanced sidebar with animations
with st.sidebar:
    st.markdown("""
        <div style="text-align: center; padding: 1.5rem 0; animation: fadeIn 1s ease-out;">
            <h1 style="font-size: 2rem; 
                       background: linear-gradient(135deg, #60A5FA, #A78BFA); 
                       -webkit-background-clip: text; 
                       -webkit-text-fill-color: transparent;
                       margin-bottom: 0.5rem;
                       text-shadow: 0 0 30px rgba(59, 130, 246, 0.5);">
                🎛️ DSP Tools
            </h1>
            <div style="height: 2px; 
                        background: linear-gradient(90deg, transparent, #3B82F6, #8B5CF6, transparent);
                        margin: 1rem 0;
                        box-shadow: 0 0 10px rgba(59, 130, 246, 0.5);
                        animation: neonPulse 2s ease-in-out infinite;">
            </div>
        </div>
        <style>
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(-20px); }
                to { opacity: 1; transform: translateY(0); }
            }
            @keyframes neonPulse {
                0%, 100% { box-shadow: 0 0 10px rgba(59, 130, 246, 0.5); }
                50% { box-shadow: 0 0 20px rgba(139, 92, 246, 0.8), 0 0 30px rgba(59, 130, 246, 0.5); }
            }
        </style>
    """, unsafe_allow_html=True)
    
    # Navigation with enhanced styling
    st.markdown('<div style="margin-top: 1rem;"></div>', unsafe_allow_html=True)
    page = st.radio(
        "Navigate",
        ["🏠 Home", "📊 Sampling & Quantization", "🌊 FFT Analysis", "🎚️ Denoising"],
        index=0,
        label_visibility="collapsed"
    )
    
    st.markdown("""
        <div style="margin: 2rem 0 1rem 0;">
            <div style="height: 1px; 
                        background: linear-gradient(90deg, transparent, rgba(59, 130, 246, 0.5), transparent);
                        margin: 1rem 0;">
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div style="text-align: center; margin-bottom: 1rem;">
            <h3 style="font-size: 1.2rem; 
                       color: #60A5FA; 
                       font-weight: 600;
                       text-shadow: 0 0 10px rgba(96, 165, 250, 0.3);">
                📂 Recent Files
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    recent_files = get_recent_files()
    if not recent_files:
        st.markdown("""
            <div style="text-align: center; 
                        padding: 1rem; 
                        background: rgba(30, 41, 59, 0.3); 
                        border-radius: 8px;
                        border: 1px solid rgba(59, 130, 246, 0.2);">
                <p style="color: #9CA3AF; font-size: 0.9rem; margin: 0;">No recent files</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        for idx, file_path in enumerate(recent_files):
            filename = os.path.basename(file_path)
            if st.button(f"🔄 {filename}", key=file_path, use_container_width=True):
                if os.path.exists(file_path):
                    data, fs = sf.read(file_path)
                    if len(data.shape) > 1:
                        data = data.mean(axis=1)
                    st.session_state['audio_data'] = data
                    st.session_state['fs'] = fs
                    st.session_state['current_file'] = filename
                    st.success(f"✅ Loaded: {filename}")
                else:
                    st.error("❌ File not found.")
    
    st.markdown("""
        <div style="margin: 2rem 0 1rem 0;">
            <div style="height: 1px; 
                        background: linear-gradient(90deg, transparent, rgba(59, 130, 246, 0.5), transparent);
                        margin: 1rem 0;">
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div style="text-align: center; 
                    padding: 1rem; 
                    background: rgba(15, 23, 42, 0.6);
                    backdrop-filter: blur(10px);
                    border-radius: 12px;
                    border: 1px solid rgba(59, 130, 246, 0.2);
                    margin-top: 2rem;">
            <p style="color: #60A5FA; 
                      font-size: 0.9rem; 
                      margin: 0;
                      font-weight: 500;">
                ⚡ Created for DSP Course
            </p>
        </div>
    """, unsafe_allow_html=True)

# Main content area
page = page.split(" ", 1)[-1]  # Remove emoji from page name

if page == "Home":
    render_header("🎵 DSP Processor App", "Advanced Digital Signal Processing Suite")
    
    # Enhanced upload section
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
            <div style="text-align: center; margin-bottom: 2rem; animation: fadeInUp 0.8s ease-out;">
                <h3 style="font-size: 1.8rem; 
                           background: linear-gradient(135deg, #60A5FA, #8B5CF6); 
                           -webkit-background-clip: text; 
                           -webkit-text-fill-color: transparent;
                           margin-bottom: 1rem;
                           text-shadow: 0 0 20px rgba(59, 130, 246, 0.3);">
                    📤 Upload Audio File
                </h3>
            </div>
            <style>
                @keyframes fadeInUp {
                    from { opacity: 0; transform: translateY(30px); }
                    to { opacity: 1; transform: translateY(0); }
                }
            </style>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader("Upload Audio", type=['wav'], label_visibility="collapsed")
        
        if uploaded_file:
            save_to_history(uploaded_file)
            
            st.session_state['uploaded_file'] = uploaded_file
            
            # Animated success message
            st.markdown("""
                <div style="background: rgba(16, 185, 129, 0.1);
                            border: 1px solid rgba(16, 185, 129, 0.3);
                            border-left: 4px solid #10B981;
                            border-radius: 12px;
                            padding: 1rem;
                            margin: 1rem 0;
                            backdrop-filter: blur(10px);
                            animation: successPulse 0.5s ease-out;">
                    <p style="color: #10B981; margin: 0; font-weight: 600;">
                        ✅ Successfully loaded: """ + uploaded_file.name + """
                    </p>
                </div>
                <style>
                    @keyframes successPulse {
                        0% { transform: scale(0.95); opacity: 0; }
                        50% { transform: scale(1.02); }
                        100% { transform: scale(1); opacity: 1; }
                    }
                </style>
            """, unsafe_allow_html=True)
            
            data, fs = sf.read(uploaded_file)
            if len(data.shape) > 1:
                data = data.mean(axis=1)
                
            st.session_state['audio_data'] = data
            st.session_state['fs'] = fs
            st.session_state['current_file'] = uploaded_file.name
            
            st.markdown('<div style="margin: 2rem 0;"></div>', unsafe_allow_html=True)
            
            # Enhanced audio player container
            st.markdown("""
                <div style="background: rgba(15, 23, 42, 0.6);
                            backdrop-filter: blur(20px);
                            border: 1px solid rgba(59, 130, 246, 0.3);
                            border-radius: 16px;
                            padding: 1.5rem;
                            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3), 0 0 40px rgba(59, 130, 246, 0.1);">
                    <p style="text-align: center; 
                              color: #60A5FA; 
                              font-weight: 600; 
                              margin-bottom: 1rem;
                              font-size: 1.1rem;">
                        🎧 Audio Preview
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            st.audio(uploaded_file)
            
    if 'current_file' in st.session_state:
        st.markdown(f"""
            <div style="text-align: center; 
                        margin-top: 3rem;
                        animation: fadeIn 1s ease-out;">
                <div style="display: inline-block;
                            background: rgba(59, 130, 246, 0.1);
                            border: 1px solid rgba(59, 130, 246, 0.3);
                            border-radius: 24px;
                            padding: 1rem 2rem;
                            backdrop-filter: blur(10px);
                            box-shadow: 0 4px 20px rgba(59, 130, 246, 0.2);">
                    <p style="margin: 0; color: #60A5FA; font-weight: 600; font-size: 1.1rem;">
                        🎼 Currently analyzing: <span style="color: #A78BFA;">{st.session_state['current_file']}</span>
                    </p>
                </div>
            </div>
        """, unsafe_allow_html=True)
    else:
        # Welcome message when no file is uploaded
        st.markdown("""
            <div style="text-align: center; 
                        margin: 4rem 2rem;
                        animation: float 3s ease-in-out infinite;">
                <div style="font-size: 4rem; margin-bottom: 1rem;">🎵</div>
                <h2 style="color: #60A5FA; 
                           font-weight: 600; 
                           margin-bottom: 1rem;
                           text-shadow: 0 0 20px rgba(59, 130, 246, 0.3);">
                    Welcome to DSP Processor
                </h2>
                <p style="color: #9CA3AF; font-size: 1.2rem; max-width: 600px; margin: 0 auto;">
                    Upload an audio file to begin analyzing and processing with advanced DSP techniques
                </p>
            </div>
            <style>
                @keyframes float {
                    0%, 100% { transform: translateY(0px); }
                    50% { transform: translateY(-20px); }
                }
            </style>
        """, unsafe_allow_html=True)

elif page == "Sampling & Quantization":
    sampling_tab.render()

elif page == "FFT Analysis":
    fft_tab.render()

elif page == "Denoising":
    denoise_tab.render()
