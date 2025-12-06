import streamlit as st
import base64

def load_css():
    """
    Injects ultra-modern glassy CSS with neon effects and animations.
    """
    st.markdown("""
        <style>
        /* Import Google Font */
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

        /* Global Styles */
        html, body, [class*="css"] {
            font-family: 'Space Grotesk', sans-serif;
            background: linear-gradient(135deg, #0a0e27 0%, #1a1c3e 50%, #0f1123 100%);
            color: #e0e7ff;
        }
        
        /* Animated background particles */
        .stApp {
            background: 
                radial-gradient(ellipse at 10% 20%, rgba(59, 130, 246, 0.15) 0%, transparent 50%),
                radial-gradient(ellipse at 90% 80%, rgba(139, 92, 246, 0.15) 0%, transparent 50%),
                radial-gradient(ellipse at 50% 50%, rgba(16, 185, 129, 0.1) 0%, transparent 50%),
                linear-gradient(135deg, #0a0e27 0%, #1a1c3e 50%, #0f1123 100%);
            background-size: 100% 100%, 100% 100%, 100% 100%, 100% 100%;
            animation: backgroundPulse 15s ease-in-out infinite;
        }
        
        @keyframes backgroundPulse {
            0%, 100% { background-position: 0% 0%, 100% 100%, 50% 50%, 0% 0%; }
            50% { background-position: 100% 100%, 0% 0%, 60% 40%, 0% 0%; }
        }
        
        /* Headers with neon glow */
        h1, h2, h3 {
            font-weight: 700;
            letter-spacing: -0.5px;
            text-shadow: 0 0 20px rgba(59, 130, 246, 0.5),
                         0 0 40px rgba(59, 130, 246, 0.3);
            animation: textGlow 3s ease-in-out infinite;
        }
        
        @keyframes textGlow {
            0%, 100% { text-shadow: 0 0 20px rgba(59, 130, 246, 0.5), 0 0 40px rgba(59, 130, 246, 0.3); }
            50% { text-shadow: 0 0 30px rgba(139, 92, 246, 0.6), 0 0 60px rgba(139, 92, 246, 0.4); }
        }
        
        /* Glassy containers */
        .stMarkdown, [data-testid="stVerticalBlock"], .element-container {
            backdrop-filter: blur(10px);
        }
        
        /* Sidebar with glass effect */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, 
                rgba(15, 23, 42, 0.95) 0%, 
                rgba(30, 41, 59, 0.9) 100%) !important;
            backdrop-filter: blur(20px) saturate(180%);
            border-right: 1px solid rgba(59, 130, 246, 0.2);
            box-shadow: 4px 0 24px rgba(0, 0, 0, 0.5),
                        inset -1px 0 1px rgba(59, 130, 246, 0.1);
        }
        
        [data-testid="stSidebar"] * {
            color: #e0e7ff !important;
        }
        
        /* Radio buttons with neon effect */
        .stRadio > div {
            background: rgba(15, 23, 42, 0.6);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(59, 130, 246, 0.3);
            border-radius: 16px;
            padding: 12px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3),
                        inset 0 1px 0 rgba(255, 255, 255, 0.05);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        }
        
        .stRadio > div:hover {
            border-color: rgba(59, 130, 246, 0.6);
            box-shadow: 0 12px 48px rgba(59, 130, 246, 0.2),
                        inset 0 1px 0 rgba(255, 255, 255, 0.1),
                        0 0 40px rgba(59, 130, 246, 0.3);
            transform: translateY(-2px);
        }
        
        /* Buttons with neon glow */
        .stButton > button {
            background: linear-gradient(135deg, 
                rgba(59, 130, 246, 0.8) 0%, 
                rgba(139, 92, 246, 0.8) 100%);
            color: white;
            border: 1px solid rgba(59, 130, 246, 0.5);
            border-radius: 12px;
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            font-family: 'Space Grotesk', sans-serif;
            letter-spacing: 0.5px;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 8px 24px rgba(59, 130, 246, 0.4),
                        inset 0 1px 0 rgba(255, 255, 255, 0.2);
            backdrop-filter: blur(10px);
            position: relative;
            overflow: hidden;
        }
        
        .stButton > button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, 
                transparent, 
                rgba(255, 255, 255, 0.3), 
                transparent);
            transition: left 0.5s;
        }
        
        .stButton > button:hover::before {
            left: 100%;
        }
        
        .stButton > button:hover {
            transform: translateY(-3px) scale(1.02);
            box-shadow: 0 12px 40px rgba(59, 130, 246, 0.6),
                        0 0 60px rgba(139, 92, 246, 0.4),
                        inset 0 1px 0 rgba(255, 255, 255, 0.3);
            border-color: rgba(139, 92, 246, 0.8);
        }
        
        .stButton > button:active {
            transform: translateY(-1px) scale(0.98);
        }

        /* Sliders with neon trail */
        .stSlider {
            padding: 20px 10px;
        }
        
        .stSlider > div > div > div > div {
            background: linear-gradient(90deg, 
                rgba(59, 130, 246, 0.8) 0%, 
                rgba(139, 92, 246, 0.8) 100%) !important;
            box-shadow: 0 0 20px rgba(59, 130, 246, 0.6),
                        0 0 40px rgba(139, 92, 246, 0.4);
            animation: sliderPulse 2s ease-in-out infinite;
        }
        
        @keyframes sliderPulse {
            0%, 100% { box-shadow: 0 0 20px rgba(59, 130, 246, 0.6), 0 0 40px rgba(139, 92, 246, 0.4); }
            50% { box-shadow: 0 0 30px rgba(59, 130, 246, 0.8), 0 0 60px rgba(139, 92, 246, 0.6); }
        }
        
        .stSlider > div > div > div {
            background: rgba(30, 41, 59, 0.6) !important;
            border: 1px solid rgba(59, 130, 246, 0.3);
            border-radius: 10px;
            backdrop-filter: blur(10px);
        }
        
        .stSlider [role="slider"] {
            background: linear-gradient(135deg, #3B82F6 0%, #8B5CF6 100%) !important;
            border: 2px solid rgba(255, 255, 255, 0.8);
            box-shadow: 0 4px 20px rgba(59, 130, 246, 0.8),
                        0 0 40px rgba(139, 92, 246, 0.6),
                        inset 0 1px 0 rgba(255, 255, 255, 0.3);
            width: 24px !important;
            height: 24px !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }
        
        .stSlider [role="slider"]:hover {
            transform: scale(1.3);
            box-shadow: 0 6px 30px rgba(59, 130, 246, 1),
                        0 0 60px rgba(139, 92, 246, 0.8);
        }

        /* File uploader with glass effect */
        [data-testid="stFileUploader"] {
            background: rgba(15, 23, 42, 0.6);
            backdrop-filter: blur(20px);
            border: 2px dashed rgba(59, 130, 246, 0.4);
            border-radius: 20px;
            padding: 2rem;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3),
                        inset 0 1px 0 rgba(255, 255, 255, 0.05);
        }
        
        [data-testid="stFileUploader"]:hover {
            border-color: rgba(59, 130, 246, 0.8);
            box-shadow: 0 12px 48px rgba(59, 130, 246, 0.3),
                        inset 0 1px 0 rgba(255, 255, 255, 0.1),
                        0 0 60px rgba(59, 130, 246, 0.2);
            transform: translateY(-4px);
        }
        
        [data-testid="stFileUploader"] section {
            pointer-events: none;
            border: none !important;
        }
        
        [data-testid="stFileUploader"] button {
            pointer-events: auto;
            cursor: pointer;
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.8) 0%, rgba(139, 92, 246, 0.8) 100%) !important;
            border: 1px solid rgba(59, 130, 246, 0.5);
            border-radius: 12px;
            padding: 0.75rem 1.5rem;
            color: white !important;
            font-weight: 600;
            box-shadow: 0 8px 24px rgba(59, 130, 246, 0.4);
            transition: all 0.3s ease;
        }
        
        [data-testid="stFileUploader"] button:hover {
            transform: scale(1.05);
            box-shadow: 0 12px 40px rgba(59, 130, 246, 0.6);
        }
        
        [data-testid="stFileUploader"] section > div > div > span {
            display: none;
        }
        
        [data-testid="stFileUploader"] section > div > div::before {
            content: "🎵 Drop your .WAV file here";
            display: block;
            font-weight: 700;
            font-size: 1.2rem;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #60A5FA, #A78BFA);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: textShimmer 3s ease-in-out infinite;
        }
        
        @keyframes textShimmer {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }
        
        /* Info/Warning boxes with glass */
        .stAlert {
            background: rgba(15, 23, 42, 0.7) !important;
            backdrop-filter: blur(20px) !important;
            border-radius: 16px !important;
            border: 1px solid rgba(59, 130, 246, 0.3) !important;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3),
                        inset 0 1px 0 rgba(255, 255, 255, 0.05) !important;
            animation: slideIn 0.5s ease-out;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        /* Success message */
        .stSuccess {
            border-left: 4px solid #10B981 !important;
            box-shadow: 0 8px 32px rgba(16, 185, 129, 0.2),
                        0 0 40px rgba(16, 185, 129, 0.1) !important;
        }
        
        /* Warning message */
        .stWarning {
            border-left: 4px solid #F59E0B !important;
            box-shadow: 0 8px 32px rgba(245, 158, 11, 0.2),
                        0 0 40px rgba(245, 158, 11, 0.1) !important;
        }
        
        /* Info message */
        .stInfo {
            border-left: 4px solid #3B82F6 !important;
            box-shadow: 0 8px 32px rgba(59, 130, 246, 0.2),
                        0 0 40px rgba(59, 130, 246, 0.1) !important;
        }
        
        /* Metric containers */
        .metric-container {
            background: rgba(15, 23, 42, 0.6);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(59, 130, 246, 0.3);
            border-radius: 16px;
            padding: 1.5rem;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3),
                        inset 0 1px 0 rgba(255, 255, 255, 0.05);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }
        
        .metric-container::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, 
                transparent, 
                rgba(59, 130, 246, 0.1), 
                transparent);
            transition: left 0.5s;
        }
        
        .metric-container:hover::before {
            left: 100%;
        }
        
        .metric-container:hover {
            border-color: rgba(59, 130, 246, 0.6);
            box-shadow: 0 12px 48px rgba(59, 130, 246, 0.3),
                        0 0 60px rgba(59, 130, 246, 0.2);
            transform: translateY(-4px);
        }
        
        /* Audio player */
        audio {
            filter: hue-rotate(0deg);
            transition: all 0.3s ease;
        }
        
        audio:hover {
            filter: hue-rotate(20deg) brightness(1.1);
        }
        
        /* Plotly charts enhancement */
        .js-plotly-plot {
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4),
                        0 0 60px rgba(59, 130, 246, 0.1);
            border: 1px solid rgba(59, 130, 246, 0.2);
            transition: all 0.4s ease;
        }
        
        .js-plotly-plot:hover {
            box-shadow: 0 12px 48px rgba(0, 0, 0, 0.5),
                        0 0 80px rgba(59, 130, 246, 0.2);
            transform: scale(1.01);
        }
        
        /* Columns */
        [data-testid="column"] {
            background: rgba(15, 23, 42, 0.3);
            backdrop-filter: blur(10px);
            border-radius: 12px;
            padding: 1rem;
            border: 1px solid rgba(59, 130, 246, 0.1);
        }
        
        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 12px;
            height: 12px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(15, 23, 42, 0.5);
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(135deg, #3B82F6, #8B5CF6);
            border-radius: 10px;
            border: 2px solid rgba(15, 23, 42, 0.5);
            box-shadow: 0 0 10px rgba(59, 130, 246, 0.5);
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(135deg, #60A5FA, #A78BFA);
            box-shadow: 0 0 20px rgba(59, 130, 246, 0.8);
        }
        
        /* Expander */
        .streamlit-expanderHeader {
            background: rgba(15, 23, 42, 0.6) !important;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(59, 130, 246, 0.3) !important;
            border-radius: 12px !important;
            transition: all 0.3s ease;
        }
        
        .streamlit-expanderHeader:hover {
            border-color: rgba(59, 130, 246, 0.6) !important;
            box-shadow: 0 4px 20px rgba(59, 130, 246, 0.2);
        }
        
        /* Dataframe */
        [data-testid="stDataFrame"] {
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid rgba(59, 130, 246, 0.3);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: rgba(15, 23, 42, 0.5);
            padding: 8px;
            border-radius: 12px;
            backdrop-filter: blur(10px);
        }
        
        .stTabs [data-baseweb="tab"] {
            background: rgba(30, 41, 59, 0.6);
            border-radius: 8px;
            border: 1px solid rgba(59, 130, 246, 0.2);
            transition: all 0.3s ease;
        }
        
        .stTabs [data-baseweb="tab"]:hover {
            background: rgba(59, 130, 246, 0.2);
            border-color: rgba(59, 130, 246, 0.5);
        }
        
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.3), rgba(139, 92, 246, 0.3)) !important;
            border-color: rgba(59, 130, 246, 0.6) !important;
            box-shadow: 0 0 20px rgba(59, 130, 246, 0.3);
        }
        
        </style>
    """, unsafe_allow_html=True)

def render_header(title, subtitle=""):
    st.markdown(f"""
        <div style="text-align: center; margin-bottom: 3rem; animation: fadeInDown 0.8s ease-out;">
            <h1 style="font-size: 3.5rem; margin-bottom: 0.5rem; 
                       background: linear-gradient(135deg, #60A5FA 0%, #A78BFA 50%, #10B981 100%); 
                       -webkit-background-clip: text; 
                       -webkit-text-fill-color: transparent;
                       background-clip: text;
                       animation: gradientShift 5s ease infinite;
                       background-size: 200% 200%;">
                {title}
            </h1>
            <p style="font-size: 1.3rem; color: #9CA3AF; font-weight: 300; letter-spacing: 2px;">{subtitle}</p>
        </div>
        <style>
            @keyframes fadeInDown {{
                from {{
                    opacity: 0;
                    transform: translateY(-30px);
                }}
                to {{
                    opacity: 1;
                    transform: translateY(0);
                }}
            }}
            @keyframes gradientShift {{
                0%, 100% {{ background-position: 0% 50%; }}
                50% {{ background-position: 100% 50%; }}
            }}
        </style>
    """, unsafe_allow_html=True)

def get_audio_download_link(audio_data, fs, filename="processed_audio.wav"):
    import soundfile as sf
    import io
    
    buffer = io.BytesIO()
    sf.write(buffer, audio_data, fs, format='WAV')
    buffer.seek(0)
    b64 = base64.b64encode(buffer.read()).decode()
    
    href = f'''<a href="data:audio/wav;base64,{b64}" download="{filename}" style="text-decoration: none;">
        <button style="background: linear-gradient(135deg, #10B981 0%, #059669 100%); 
                       color: white; 
                       border: 1px solid rgba(16, 185, 129, 0.5); 
                       padding: 12px 24px; 
                       border-radius: 12px; 
                       cursor: pointer; 
                       font-weight: 700;
                       font-size: 1rem;
                       letter-spacing: 0.5px;
                       box-shadow: 0 8px 24px rgba(16, 185, 129, 0.4), 0 0 40px rgba(16, 185, 129, 0.2);
                       transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                       backdrop-filter: blur(10px);"
                onmouseover="this.style.transform='translateY(-4px) scale(1.05)'; this.style.boxShadow='0 12px 40px rgba(16, 185, 129, 0.6), 0 0 60px rgba(16, 185, 129, 0.3)';"
                onmouseout="this.style.transform='translateY(0) scale(1)'; this.style.boxShadow='0 8px 24px rgba(16, 185, 129, 0.4), 0 0 40px rgba(16, 185, 129, 0.2)';">
            💾 Download Processed Audio
        </button>
    </a>'''
    return href

import json
import os

RECENT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'output', 'recent')
HISTORY_FILE = os.path.join(RECENT_DIR, 'history.json')

def save_to_history(uploaded_file):
    """
    Saves the uploaded file to the recent directory and updates history.json.
    """
    if not os.path.exists(RECENT_DIR):
        os.makedirs(RECENT_DIR)
        
    file_path = os.path.join(RECENT_DIR, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    history = []
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            try:
                history = json.load(f)
            except:
                history = []
    
    if file_path in history:
        history.remove(file_path)
        
    history.insert(0, file_path)
    
    history = history[:5]
    
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f)
        
    return file_path

def get_recent_files():
    """
    Returns a list of recent file paths.
    """
    if not os.path.exists(HISTORY_FILE):
        return []
        
    with open(HISTORY_FILE, 'r') as f:
        try:
            return json.load(f)
        except:
            return []
