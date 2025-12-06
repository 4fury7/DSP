import streamlit as st
import numpy as np
import plotly.graph_objects as go
from dsp.sampler import sample_signal, quantize_signal
from app.utils import render_header

def render():
    render_header("📊 Sampling & Quantization", "Explore signal discretization and quantization effects")
    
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
    
    # Enhanced controls section
    st.markdown("""
        <div style="margin: 2rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #60A5FA, #8B5CF6);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(59, 130, 246, 0.3);
                       animation: shimmer 3s ease-in-out infinite;">
                🎛️ Processing Controls
            </h3>
        </div>
        <style>
            @keyframes shimmer {
                0%, 100% { opacity: 1; }
                50% { opacity: 0.8; }
            }
        </style>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    from dsp.fft_processor import compute_fft
    f_orig, mag_orig, _ = compute_fft(data, fs, window_type='Hann', scale='Linear')
    threshold = 0.01 * np.max(mag_orig)
    significant_freqs = f_orig[mag_orig > threshold]
    f_max = np.max(significant_freqs) if len(significant_freqs) > 0 else 0
    nyquist_rate = 2 * f_max
    
    with col1:
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6);
                        backdrop-filter: blur(20px);
                        border: 1px solid rgba(59, 130, 246, 0.3);
                        border-radius: 16px;
                        padding: 1.5rem;
                        margin-bottom: 1rem;
                        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">
                <h4 style="color: #60A5FA; 
                           margin-bottom: 1rem;
                           font-size: 1.2rem;
                           text-shadow: 0 0 10px rgba(59, 130, 246, 0.3);">
                    🔊 Sampling Rate
                </h4>
            </div>
        """, unsafe_allow_html=True)
        
        new_fs = st.slider(
            "Sampling Rate (Hz)", 
            min_value=1000, 
            max_value=44100, 
            value=fs if fs <= 44100 else 44100,
            step=1000,
            help="Nyquist Theorem: fs must be >= 2 * f_max"
        )
        
        if new_fs < nyquist_rate:
            st.markdown(f"""
                <div style="background: rgba(239, 68, 68, 0.1);
                            border: 1px solid rgba(239, 68, 68, 0.3);
                            border-left: 4px solid #EF4444;
                            border-radius: 12px;
                            padding: 1rem;
                            backdrop-filter: blur(10px);
                            animation: warningPulse 1.5s ease-in-out infinite;">
                    <p style="margin: 0; color: #EF4444; font-weight: 600;">
                        ⚠️ Aliasing Warning!
                    </p>
                    <p style="margin: 0.5rem 0 0 0; color: #F87171; font-size: 0.9rem;">
                        Sampling rate is below Nyquist rate ({nyquist_rate:.0f} Hz)
                    </p>
                </div>
                <style>
                    @keyframes warningPulse {{
                        0%, 100% {{ box-shadow: 0 4px 20px rgba(239, 68, 68, 0.2); }}
                        50% {{ box-shadow: 0 8px 40px rgba(239, 68, 68, 0.4); }}
                    }}
                </style>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div style="background: rgba(16, 185, 129, 0.1);
                            border: 1px solid rgba(16, 185, 129, 0.3);
                            border-left: 4px solid #10B981;
                            border-radius: 12px;
                            padding: 1rem;
                            backdrop-filter: blur(10px);
                            box-shadow: 0 4px 20px rgba(16, 185, 129, 0.2);">
                    <p style="margin: 0; color: #10B981; font-weight: 600;">
                        ✅ Sampling rate is sufficient
                    </p>
                    <p style="margin: 0.5rem 0 0 0; color: #34D399; font-size: 0.9rem;">
                        Nyquist rate: {nyquist_rate:.0f} Hz
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
    with col2:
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
                           text-shadow: 0 0 10px rgba(139, 92, 246, 0.3);">
                    📊 Quantization Level
                </h4>
            </div>
        """, unsafe_allow_html=True)
        
        n_bits = st.slider(
            "Quantization Bits", 
            min_value=2, 
            max_value=16, 
            value=8,
            help="Higher bits = Less quantization noise"
        )
        
    resampled_signal, t_resampled = sample_signal(data, fs, new_fs)
    quantized_signal, error = quantize_signal(resampled_signal, n_bits)
    
    # Visualization section
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #10B981, #059669);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(16, 185, 129, 0.3);">
                📊 Signal Visualization
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    zoom_range = st.slider("🔍 Zoom Range (Samples)", 0, len(data), (0, min(1000, len(data))))
    start_idx, end_idx = zoom_range
    
    ratio = new_fs / fs
    start_res = int(start_idx * ratio)
    end_res = int(end_idx * ratio)
    
    fig = go.Figure()
    
    t_orig = np.arange(start_idx, end_idx) / fs
    y_orig = data[start_idx:end_idx]
    
    max_plot_points = 5000
    if len(t_orig) > max_plot_points:
        step = int(np.ceil(len(t_orig) / max_plot_points))
        t_plot = t_orig[::step]
        y_plot = y_orig[::step]
        st.markdown(f"""
            <div style="text-align: center;
                        background: rgba(59, 130, 246, 0.1);
                        border: 1px solid rgba(59, 130, 246, 0.2);
                        border-radius: 8px;
                        padding: 0.5rem 1rem;
                        margin-bottom: 1rem;
                        display: inline-block;">
                <p style="margin: 0; color: #60A5FA; font-size: 0.9rem;">
                    ℹ️ Visualizing 1 out of every {step} samples for performance
                </p>
            </div>
        """, unsafe_allow_html=True)
    else:
        t_plot = t_orig
        y_plot = y_orig

    fig.add_trace(go.Scatter(
        x=t_plot, 
        y=y_plot,
        mode='lines',
        name='Original Signal',
        line=dict(color='#3B82F6', width=2.5),
        opacity=0.8,
        fill='tozeroy',
        fillcolor='rgba(59, 130, 246, 0.1)'
    ))
    
    t_new = t_resampled[start_res:end_res]
    y_new = quantized_signal[start_res:end_res]
    
    if len(t_new) > max_plot_points:
        step_new = int(np.ceil(len(t_new) / max_plot_points))
        t_new_plot = t_new[::step_new]
        y_new_plot = y_new[::step_new]
    else:
        t_new_plot = t_new
        y_new_plot = y_new
    
    fig.add_trace(go.Scatter(
        x=t_new_plot, 
        y=y_new_plot,
        mode='lines+markers',
        name=f'Sampled ({new_fs}Hz) & Quantized ({n_bits}-bit)',
        line=dict(color='#EF4444', width=2.5, shape='hv'),
        marker=dict(size=6, color='#EF4444', 
                   line=dict(color='white', width=1),
                   symbol='circle')
    ))
    
    fig.update_layout(
        title={
            'text': "🌊 Waveform Comparison",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20, 'color': '#60A5FA'}
        },
        xaxis_title="Time (s)",
        yaxis_title="Amplitude",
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
            gridcolor='rgba(59, 130, 246, 0.1)',
            zerolinecolor='rgba(59, 130, 246, 0.2)'
        ),
        yaxis=dict(
            gridcolor='rgba(59, 130, 246, 0.1)',
            zerolinecolor='rgba(59, 130, 246, 0.2)'
        )
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Quantization error section
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #F59E0B, #D97706);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(245, 158, 11, 0.3);">
                📉 Quantization Error Analysis
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    fig_err = go.Figure()
    fig_err.add_trace(go.Scatter(
        x=t_new,
        y=error[start_res:end_res],
        mode='lines',
        name='Error',
        line=dict(color='#F59E0B', width=2),
        fill='tozeroy',
        fillcolor='rgba(245, 158, 11, 0.2)'
    ))
    
    fig_err.update_layout(
        title={
            'text': "⚡ Quantization Noise (e[n])",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18, 'color': '#F59E0B'}
        },
        xaxis_title="Time (s)",
        yaxis_title="Error Amplitude",
        template="plotly_dark",
        height=350,
        plot_bgcolor='rgba(15, 23, 42, 0.6)',
        paper_bgcolor='rgba(0, 0, 0, 0)',
        xaxis=dict(
            gridcolor='rgba(245, 158, 11, 0.1)',
            zerolinecolor='rgba(245, 158, 11, 0.2)'
        ),
        yaxis=dict(
            gridcolor='rgba(245, 158, 11, 0.1)',
            zerolinecolor='rgba(245, 158, 11, 0.2)'
        )
    )
    
    st.plotly_chart(fig_err, use_container_width=True)
    
    # Metrics section
    st.markdown("""
        <div style="margin: 3rem 0 1.5rem 0;">
            <h3 style="text-align: center;
                       font-size: 1.8rem;
                       background: linear-gradient(135deg, #8B5CF6, #7C3AED);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       text-shadow: 0 0 20px rgba(139, 92, 246, 0.3);">
                📈 Performance Metrics
            </h3>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class="metric-container" style="text-align: center;">
            <div style="background: linear-gradient(135deg, rgba(59, 130, 246, 0.2), rgba(139, 92, 246, 0.2));
                        padding: 2rem;
                        border-radius: 16px;">
                <div style="font-size: 1rem; color: #9CA3AF; margin-bottom: 0.5rem; font-weight: 500;">
                    Quantization Levels (L)
                </div>
                <div style="font-size: 3rem; 
                            font-weight: 700;
                            background: linear-gradient(135deg, #60A5FA, #A78BFA);
                            -webkit-background-clip: text;
                            -webkit-text-fill-color: transparent;
                            text-shadow: 0 0 40px rgba(59, 130, 246, 0.5);">
                    {2**n_bits:,}
                </div>
                <div style="font-size: 0.9rem; color: #60A5FA; margin-top: 0.5rem;">
                    2^{n_bits} levels
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        p_signal = np.mean(resampled_signal**2)
        p_noise = np.mean(error**2)
        
        snr = 10 * np.log10(p_signal / p_noise) if p_noise > 0 else float('inf')
        
        snr_color = "#10B981" if snr > 40 else "#F59E0B" if snr > 20 else "#EF4444"
        
        st.markdown(f"""
        <div class="metric-container" style="text-align: center;">
            <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(5, 150, 105, 0.2));
                        padding: 2rem;
                        border-radius: 16px;">
                <div style="font-size: 1rem; color: #9CA3AF; margin-bottom: 0.5rem; font-weight: 500;">
                    Signal-to-Noise Ratio
                </div>
                <div style="font-size: 3rem; 
                            font-weight: 700;
                            color: {snr_color};
                            text-shadow: 0 0 40px {snr_color}80;">
                    {snr:.1f}
                </div>
                <div style="font-size: 0.9rem; color: #10B981; margin-top: 0.5rem;">
                    dB
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
