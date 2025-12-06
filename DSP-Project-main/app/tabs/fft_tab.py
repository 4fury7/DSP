import streamlit as st
import numpy as np
import plotly.graph_objects as go
from dsp.fft_processor import compute_fft
from app.utils import render_header

def render():
    render_header("🌊 FFT Analysis", "Frequency Domain Decomposition & Spectral Analysis")
    
    if 'audio_data' not in st.session_state:
        st.markdown("""
            <div style="text-align: center; 
                        margin: 4rem 2rem;
                        padding: 3rem;
                        background: rgba(239, 68, 68, 0.1);
                        border: 2px solid rgba(239, 68, 68, 0.3);
                        border-radius: 20px;
                        backdrop-filter: blur(10px);
                        animation: pulse 2s ease-in-out infinite;">
                <div style="font-size: 4rem; margin-bottom: 1rem;">⚠️</div>
                <h3 style="color: #EF4444; margin-bottom: 1rem;">No Audio File Loaded</h3>
                <p style="color: #9CA3AF; font-size: 1.1rem;">
                    Please upload an audio file in the Home tab first
                </p>
            </div>
            <style>
                @keyframes pulse {
                    0%, 100% { transform: scale(1); }
                    50% { transform: scale(1.02); }
                }
            </style>
        """, unsafe_allow_html=True)
        return

    data = st.session_state['audio_data']
    fs = st.session_state['fs']
    
    # Theory section with glassmorphism
    st.markdown("""
        <div style="background: rgba(15, 23, 42, 0.6);
                    backdrop-filter: blur(20px);
                    border: 1px solid rgba(59, 130, 246, 0.3);
                    border-radius: 20px;
                    padding: 2rem;
                    margin: 2rem 0;
                    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3), 0 0 40px rgba(59, 130, 246, 0.1);
                    animation: fadeIn 1s ease-out;">
            <h3 style="color: #60A5FA; 
                       text-align: center;
                       margin-bottom: 1.5rem;
                       font-size: 1.5rem;
                       text-shadow: 0 0 20px rgba(59, 130, 246, 0.4);">
                📚 Fourier Transform Theory
            </h3>
        </div>
        <style>
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }
        </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    **Fourier Analysis** decomposes a signal into its constituent frequencies. 
    It transforms the signal from the *Time Domain* to the *Frequency Domain*, 
    revealing the dominant frequencies (basis functions) that make up the sound.
    
    **Algorithm**: This app uses the **Fast Fourier Transform (FFT)**, typically implemented using the **Cooley-Tukey algorithm**, to efficiently compute the Discrete Fourier Transform (DFT).
    """)
    
    st.latex(r"X[k] = \sum_{n=0}^{N-1} x[n] e^{-j2\pi \frac{kn}{N}}")
    
    st.markdown("""
    where $x[n]$ is the input signal, $X[k]$ is the spectrum, $N$ is the number of samples, and $k$ is the frequency index.
    
    **Signal-to-Noise Ratio (SNR)**:
    """)
    
    st.latex(r"SNR = 10 \cdot \log_{10}\left(\frac{P_{signal}}{P_{noise}}\right)")
    
    st.markdown("""
    where $P_{signal}$ is the peak power and $P_{noise}$ is the mean power of the rest of the spectrum.
    """)
    
    # Controls section
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6);
                        backdrop-filter: blur(20px);
                        border: 1px solid rgba(139, 92, 246, 0.3);
                        border-radius: 16px;
                        padding: 1.5rem;
                        margin-bottom: 1rem;
                        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">
                <h4 style="color: #A78BFA; 
                           margin-bottom: 1rem;
                           font-size: 1.2rem;
                           text-align: center;
                           text-shadow: 0 0 10px rgba(139, 92, 246, 0.3);">
                    🎛️ Display Controls
                </h4>
            </div>
        """, unsafe_allow_html=True)
        
        scale = st.radio(
            "Magnitude Scale",
            ["Linear", "Log"],
            horizontal=True,
            label_visibility="collapsed"
        )
        
    freqs, magnitude_linear, phase = compute_fft(data, fs, window_type='Hann', scale='Linear')

    with col2:
        peak_idx = np.argmax(magnitude_linear)
        p_signal = magnitude_linear[peak_idx]**2
        
        mask = np.ones(len(magnitude_linear), dtype=bool)
        mask[max(0, peak_idx-2):min(len(magnitude_linear), peak_idx+3)] = False
        
        if np.any(mask):
            p_noise = np.mean(magnitude_linear[mask]**2)
            snr = 10 * np.log10(p_signal / p_noise) if p_noise > 0 else float('inf')
        else:
            snr = float('inf')
        
        snr_color = "#10B981" if snr > 40 else "#F59E0B" if snr > 20 else "#EF4444"
        
        st.markdown(f"""
            <div style="background: rgba(15, 23, 42, 0.6);
                        backdrop-filter: blur(20px);
                        border: 1px solid rgba(16, 185, 129, 0.3);
                        border-radius: 16px;
                        padding: 2rem;
                        text-align: center;
                        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
                        transition: all 0.4s ease;
                        animation: metricPulse 3s ease-in-out infinite;">
                <div style="font-size: 0.9rem; color: #9CA3AF; margin-bottom: 0.5rem; font-weight: 500;">
                    Signal-to-Noise Ratio
                </div>
                <div style="font-size: 2.5rem; 
                            font-weight: 700;
                            color: {snr_color};
                            text-shadow: 0 0 30px {snr_color}80;
                            margin: 0.5rem 0;">
                    {snr:.2f}
                </div>
                <div style="font-size: 1rem; color: {snr_color}; font-weight: 600;">
                    dB
                </div>
            </div>
            <style>
                @keyframes metricPulse {{
                    0%, 100% {{ box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3); }}
                    50% {{ box-shadow: 0 12px 48px rgba(16, 185, 129, 0.3), 0 0 60px rgba(16, 185, 129, 0.2); }}
                }}
            </style>
        """, unsafe_allow_html=True)
        
    if scale == "Log":
        magnitude = 20 * np.log10(magnitude_linear + 1e-10)
    else:
        magnitude = magnitude_linear
    
    # Spectrum visualization
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #8B5CF6, #7C3AED);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(139, 92, 246, 0.3);">
                📊 Frequency Spectrum
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    fig_mag = go.Figure()
    
    fig_mag.add_trace(go.Scatter(
        x=freqs,
        y=magnitude,
        mode='lines',
        name='Magnitude',
        line=dict(color='#8B5CF6', width=2.5),
        fill='tozeroy',
        fillcolor='rgba(139, 92, 246, 0.3)',
        hovertemplate='<b>Frequency</b>: %{x:.2f} Hz<br><b>Magnitude</b>: %{y:.2f}<extra></extra>'
    ))
    
    fig_mag.update_layout(
        title={
            'text': f"🌈 Magnitude Spectrum ({scale} Scale)",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20, 'color': '#A78BFA'}
        },
        xaxis_title="Frequency (Hz)",
        yaxis_title="Magnitude (dB)" if scale == "Log" else "Magnitude",
        template="plotly_dark",
        height=550,
        plot_bgcolor='rgba(15, 23, 42, 0.6)',
        paper_bgcolor='rgba(0, 0, 0, 0)',
        xaxis=dict(
            gridcolor='rgba(139, 92, 246, 0.1)',
            zerolinecolor='rgba(139, 92, 246, 0.2)',
            showgrid=True
        ),
        yaxis=dict(
            gridcolor='rgba(139, 92, 246, 0.1)',
            zerolinecolor='rgba(139, 92, 246, 0.2)',
            showgrid=True
        ),
        hovermode='x unified'
    )
    
    st.plotly_chart(fig_mag, use_container_width=True)
    
    # Peak frequencies section
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #60A5FA, #3B82F6);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(59, 130, 246, 0.3);">
                🎯 Peak Frequencies
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    if len(magnitude) > 1:
        mag_no_dc = magnitude[1:]
        freqs_no_dc = freqs[1:]
        
        top_indices = np.argsort(mag_no_dc)[-5:][::-1]
        top_freqs = freqs_no_dc[top_indices]
        top_mags = mag_no_dc[top_indices]
        
        cols = st.columns(5)
        
        colors = ['#60A5FA', '#8B5CF6', '#10B981', '#F59E0B', '#EF4444']
        
        for i, (f, m) in enumerate(zip(top_freqs, top_mags)):
            with cols[i]:
                if scale == "Linear":
                    mag_str = f"{m:.5f}"
                else:
                    mag_str = f"{m:.2f} dB"
                
                color = colors[i]
                    
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, rgba(15, 23, 42, 0.8), rgba(30, 41, 59, 0.8));
                            backdrop-filter: blur(20px);
                            padding: 1.5rem;
                            border-radius: 16px;
                            text-align: center;
                            border: 2px solid {color}40;
                            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4), 0 0 40px {color}30;
                            transition: all 0.4s ease;
                            animation: peakFade {0.5 + i*0.1}s ease-out;
                            position: relative;
                            overflow: hidden;"
                     onmouseover="this.style.transform='translateY(-8px) scale(1.05)'; this.style.boxShadow='0 12px 48px rgba(0, 0, 0, 0.5), 0 0 60px {color}50';"
                     onmouseout="this.style.transform='translateY(0) scale(1)'; this.style.boxShadow='0 8px 32px rgba(0, 0, 0, 0.4), 0 0 40px {color}30';">
                    <div style="position: absolute; top: 0; left: 0; right: 0; height: 4px; 
                                background: linear-gradient(90deg, transparent, {color}, transparent);
                                box-shadow: 0 0 10px {color};"></div>
                    <div style="color: #9CA3AF; font-size: 0.8rem; margin-bottom: 0.5rem; font-weight: 500;">
                        Peak #{i+1}
                    </div>
                    <div style="font-weight: 700; 
                                font-size: 1.8rem;
                                color: {color}; 
                                margin: 0.5rem 0;
                                text-shadow: 0 0 20px {color}80;">
                        {f:.1f}
                    </div>
                    <div style="color: #9CA3AF; font-size: 0.75rem; margin-bottom: 0.5rem;">Hz</div>
                    <div style="font-size: 0.85rem; color: {color}cc; font-weight: 500;">{mag_str}</div>
                </div>
                <style>
                    @keyframes peakFade {{
                        from {{ opacity: 0; transform: translateY(20px); }}
                        to {{ opacity: 1; transform: translateY(0); }}
                    }}
                </style>
                """, unsafe_allow_html=True)
