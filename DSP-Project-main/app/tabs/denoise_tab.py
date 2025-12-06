import streamlit as st
import numpy as np
import plotly.graph_objects as go
from scipy.signal import spectrogram
from dsp.filter_processor import apply_lowpass, apply_spectral_subtraction, apply_wiener_filter
from dsp.fft_processor import compute_fft
from app.utils import render_header, get_audio_download_link

def render():
    render_header("🎚️ Noise Cancellation", "Advanced Audio Filtering & Denoising")
    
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
    
    # Theory section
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
                📘 Low-Pass Filter Theory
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
    **Low-pass filters** are designed to pass signals with a frequency lower than a certain cutoff frequency and attenuate signals with frequencies higher than the cutoff frequency.
    """)
    
    st.latex(r"|H(j\omega)| = \frac{1}{\sqrt{1 + (\frac{\omega}{\omega_c})^{2n}}}")
    
    st.markdown("""
    In audio processing, they are commonly used for **denoising** by removing high-frequency hiss or static noise while preserving the core audio content (voice, music) which typically resides in lower frequencies.
    
    The recommended cutoff frequency $f_{c}$ is determined such that 95% of the total spectral energy is contained below it:
    """)
    
    st.latex(r"\sum_{f=0}^{f_{c}} |X(f)|^2 = 0.95 \times \sum_{f=0}^{f_{max}} |X(f)|^2")
    
    st.markdown("""
    This threshold is chosen to preserve the majority of the signal's energy (and thus information) while filtering out high-frequency noise components that typically carry less significant information.
    """)
    
    # Controls section
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #60A5FA, #8B5CF6);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(59, 130, 246, 0.3);">
                🎛️ Filter Configuration
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    method = "Low-pass Filter"
    
    from dsp.fft_processor import compute_fft
    f_spec, mag_spec, _ = compute_fft(data, fs, window_type='Hann', scale='Linear')
    total_energy = np.sum(mag_spec**2)
    cumulative_energy = np.cumsum(mag_spec**2)
    idx_95 = np.searchsorted(cumulative_energy, 0.95 * total_energy)
    effective_cutoff = f_spec[idx_95]
    
    st.markdown(f"""
        <div style="background: rgba(16, 185, 129, 0.1);
                    border: 1px solid rgba(16, 185, 129, 0.3);
                    border-left: 4px solid #10B981;
                    border-radius: 16px;
                    padding: 1.5rem;
                    margin: 1.5rem 0;
                    backdrop-filter: blur(10px);
                    box-shadow: 0 4px 20px rgba(16, 185, 129, 0.2);
                    animation: infoGlow 3s ease-in-out infinite;">
            <div style="display: flex; align-items: center; justify-content: center;">
                <div style="font-size: 2rem; margin-right: 1rem;">💡</div>
                <div>
                    <div style="color: #10B981; font-weight: 600; font-size: 1.1rem; margin-bottom: 0.3rem;">
                        Recommended Cutoff Frequency (95% Energy)
                    </div>
                    <div style="color: #34D399; font-size: 1.8rem; font-weight: 700;
                                text-shadow: 0 0 20px rgba(16, 185, 129, 0.5);">
                        {effective_cutoff:.0f} Hz
                    </div>
                </div>
            </div>
        </div>
        <style>
            @keyframes infoGlow {{
                0%, 100% {{ box-shadow: 0 4px 20px rgba(16, 185, 129, 0.2); }}
                50% {{ box-shadow: 0 8px 40px rgba(16, 185, 129, 0.4), 0 0 60px rgba(16, 185, 129, 0.2); }}
            }}
        </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div style="background: rgba(15, 23, 42, 0.6);
                    backdrop-filter: blur(20px);
                    border: 1px solid rgba(139, 92, 246, 0.3);
                    border-radius: 16px;
                    padding: 2rem;
                    margin: 1.5rem 0;
                    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">
            <h4 style="color: #A78BFA; 
                       margin-bottom: 1.5rem;
                       text-align: center;
                       font-size: 1.2rem;
                       text-shadow: 0 0 10px rgba(139, 92, 246, 0.3);">
                🎚️ Cutoff Frequency Control
            </h4>
        </div>
    """, unsafe_allow_html=True)
    
    cutoff = st.slider(
        "Cutoff Frequency (Hz)",
        min_value=100,
        max_value=int(fs/2)-100,
        value=int(effective_cutoff) if 100 < effective_cutoff < (fs/2)-100 else 3000,
        step=100
    )
    
    processed_data = apply_lowpass(data, fs, cutoff)
    
    # Audio preview section
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #10B981, #059669);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(16, 185, 129, 0.3);">
                🎧 Audio Preview
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6);
                        backdrop-filter: blur(20px);
                        border: 1px solid rgba(59, 130, 246, 0.3);
                        border-radius: 16px;
                        padding: 1.5rem;
                        text-align: center;
                        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
                        margin-bottom: 1rem;">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">🎵</div>
                <h4 style="color: #60A5FA; margin-bottom: 1rem; font-size: 1.1rem;">
                    Original Audio
                </h4>
            </div>
        """, unsafe_allow_html=True)
        st.audio(data, sample_rate=fs)
        
    with col2:
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6);
                        backdrop-filter: blur(20px);
                        border: 1px solid rgba(16, 185, 129, 0.3);
                        border-radius: 16px;
                        padding: 1.5rem;
                        text-align: center;
                        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
                        margin-bottom: 1rem;">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">✨</div>
                <h4 style="color: #10B981; margin-bottom: 1rem; font-size: 1.1rem;">
                    Filtered Audio
                </h4>
            </div>
        """, unsafe_allow_html=True)
        st.audio(processed_data, sample_rate=fs)
    
    st.markdown('<div style="text-align: center; margin: 2rem 0;">', unsafe_allow_html=True)
    st.markdown(get_audio_download_link(processed_data, fs, f"cleaned_{method.lower().replace(' ', '_')}.wav"), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Spectrogram comparison
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #8B5CF6, #7C3AED);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(139, 92, 246, 0.3);">
                📊 Spectrogram Analysis
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    f_orig, t_orig, Sxx_orig = spectrogram(data, fs)
    f_proc, t_proc, Sxx_proc = spectrogram(processed_data, fs)
    
    Sxx_orig_log = 10 * np.log10(Sxx_orig + 1e-10)
    Sxx_proc_log = 10 * np.log10(Sxx_proc + 1e-10)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig1 = go.Figure(data=go.Heatmap(
            z=Sxx_orig_log,
            x=t_orig,
            y=f_orig,
            colorscale='Viridis',
            hovertemplate='Time: %{x:.2f}s<br>Frequency: %{y:.1f}Hz<br>Power: %{z:.1f}dB<extra></extra>'
        ))
        fig1.update_layout(
            title={
                'text': "🔵 Original Spectrogram",
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 16, 'color': '#60A5FA'}
            },
            xaxis_title="Time (s)",
            yaxis_title="Frequency (Hz)",
            template="plotly_dark",
            height=450,
            plot_bgcolor='rgba(15, 23, 42, 0.6)',
            paper_bgcolor='rgba(0, 0, 0, 0)',
            xaxis=dict(gridcolor='rgba(59, 130, 246, 0.1)'),
            yaxis=dict(gridcolor='rgba(59, 130, 246, 0.1)')
        )
        st.plotly_chart(fig1, use_container_width=True)
        
    with col2:
        fig2 = go.Figure(data=go.Heatmap(
            z=Sxx_proc_log,
            x=t_proc,
            y=f_proc,
            colorscale='Viridis',
            hovertemplate='Time: %{x:.2f}s<br>Frequency: %{y:.1f}Hz<br>Power: %{z:.1f}dB<extra></extra>'
        ))
        fig2.update_layout(
            title={
                'text': "🟢 Processed Spectrogram",
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 16, 'color': '#10B981'}
            },
            xaxis_title="Time (s)",
            yaxis_title="Frequency (Hz)",
            template="plotly_dark",
            height=450,
            plot_bgcolor='rgba(15, 23, 42, 0.6)',
            paper_bgcolor='rgba(0, 0, 0, 0)',
            xaxis=dict(gridcolor='rgba(16, 185, 129, 0.1)'),
            yaxis=dict(gridcolor='rgba(16, 185, 129, 0.1)')
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    # Frequency spectrum comparison
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #F59E0B, #D97706);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(245, 158, 11, 0.3);">
                📉 Frequency Spectrum Comparison
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    freqs_orig, mag_orig, _ = compute_fft(data, fs, window_type='Hann', scale='Log')
    freqs_proc, mag_proc, _ = compute_fft(processed_data, fs, window_type='Hann', scale='Log')
    
    fig_spec = go.Figure()
    
    fig_spec.add_trace(go.Scatter(
        x=freqs_orig,
        y=mag_orig,
        mode='lines',
        name='Original Signal',
        line=dict(color='#3B82F6', width=2),
        opacity=0.7,
        hovertemplate='Frequency: %{x:.2f}Hz<br>Magnitude: %{y:.2f}dB<extra></extra>'
    ))
    
    fig_spec.add_trace(go.Scatter(
        x=freqs_proc,
        y=mag_proc,
        mode='lines',
        name='Filtered Signal',
        line=dict(color='#10B981', width=2.5),
        opacity=0.9,
        hovertemplate='Frequency: %{x:.2f}Hz<br>Magnitude: %{y:.2f}dB<extra></extra>'
    ))
    
    # Add cutoff frequency line
    fig_spec.add_vline(
        x=cutoff,
        line_dash="dash",
        line_color="#F59E0B",
        line_width=2,
        annotation_text=f"Cutoff: {cutoff}Hz",
        annotation_position="top"
    )
    
    fig_spec.update_layout(
        title={
            'text': "🌊 Magnitude Spectrum Comparison (Log Scale)",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18, 'color': '#F59E0B'}
        },
        xaxis_title="Frequency (Hz)",
        yaxis_title="Magnitude (dB)",
        template="plotly_dark",
        height=550,
        plot_bgcolor='rgba(15, 23, 42, 0.6)',
        paper_bgcolor='rgba(0, 0, 0, 0)',
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor='rgba(15, 23, 42, 0.8)',
            bordercolor='rgba(59, 130, 246, 0.3)',
            borderwidth=1
        ),
        xaxis=dict(
            gridcolor='rgba(245, 158, 11, 0.1)',
            zerolinecolor='rgba(245, 158, 11, 0.2)'
        ),
        yaxis=dict(
            gridcolor='rgba(245, 158, 11, 0.1)',
            zerolinecolor='rgba(245, 158, 11, 0.2)'
        ),
        hovermode='x unified'
    )
    
    st.plotly_chart(fig_spec, use_container_width=True)
