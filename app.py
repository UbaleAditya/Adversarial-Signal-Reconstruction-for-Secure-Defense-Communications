import streamlit as st
import numpy as np
import tensorflow as tf
import plotly.graph_objects as go
import pyaudio
import time

# --- INITIAL SETUP ---
st.set_page_config(page_title="Sector7: Signal Intel", layout="wide")
st.markdown("<h1 style='text-align: center; color: #00FF00;'>🛡️ SECTOR 7: TACTICAL SIGNAL INTELLIGENCE</h1>", unsafe_allow_html=True)

# 1. MATHEMATICAL METRICS
def calculate_snr(signal, noise):
    sig_pwr = np.mean(signal**2)
    noise_pwr = np.mean(noise**2)
    return 10 * np.log10(sig_pwr / (noise_pwr + 1e-6))

# 2. LOAD MODEL
@st.cache_resource
def load_model():
    return tf.keras.models.load_model('sector7_signal_recovery.h5', compile=False)

try:
    model = load_model()
except:
    st.error("Error: Trained model file not found! Run defense_ai.py first.")
    st.stop()

# 3. SIDEBAR CONTROLS
st.sidebar.header("🕹️ MISSION CONTROL")
run_system = st.sidebar.toggle("SYSTEM POWER", value=False)
mic_on = st.sidebar.toggle("MIC INPUT CAPTURE", value=True)
jamming_active = st.sidebar.checkbox("ACTIVATE ENEMY JAMMING", value=True)

# --- THE GREEN LIGHT INDICATOR ---
st.sidebar.markdown("### 🎤 MIC STATUS")
mic_indicator = st.sidebar.empty()

st.sidebar.markdown("---")
st.sidebar.header("📡 INTERFERENCE SETTINGS")
jam_freq = st.sidebar.slider("Jamming Freq (Hz)", 100, 1000, 450)
jam_pwr = st.sidebar.slider("Jamming Power", 0.0, 5.0, 1.0)

# 4. AUDIO CONFIG
RATE, CHUNK = 8000, 1024
p = pyaudio.PyAudio()

# 5. UI LAYOUT
col1, col2 = st.columns(2)
with col1:
    st.subheader("🔴 FIELD INPUT (MIC + JAMMING)")
    input_plot = st.empty()
with col2:
    st.subheader("🟢 SECTOR7 CLEANED OUTPUT")
    output_plot = st.empty()

# 6. LIVE CORE LOOP
if run_system:
    stream = p.open(format=pyaudio.paFloat32, channels=1, rate=RATE, input=True, frames_per_buffer=CHUNK)
    st.sidebar.success("📡 SCANNING SPECTRUM...")
    
    try:
        while True:
            # A. Capture Live Mic
            raw_data = stream.read(CHUNK, exception_on_overflow=False)
            
            # Logic for MIC INPUT CAPTURE toggle
            if mic_on:
                voice = np.frombuffer(raw_data, dtype=np.float32)
            else:
                voice = np.zeros(CHUNK) # No sound taken if toggle is off

            # B. VOICE ACTIVITY DETECTION (The "Green Light" Logic)
            volume = np.linalg.norm(voice) * 10
            if volume > 0.5 and mic_on:
                # Green Light On (Emoji based for simplicity and speed)
                mic_indicator.markdown("## 🟢 VOICE DETECTED")
            else:
                # Grey Light Off
                mic_indicator.markdown("## ⚫ NO INPUT")

            # C. Conditional Signal Mixing
            t = np.linspace(0, CHUNK/RATE, CHUNK)
            if jamming_active:
                jammer_wave = jam_pwr * np.sin(2 * np.pi * jam_freq * t)
                static = np.random.normal(0, 0.05, CHUNK)
                final_input = (voice + jammer_wave + static).reshape(1, 1024, 1)
            else:
                jammer_wave = np.zeros(CHUNK)
                final_input = voice.reshape(1, 1024, 1)
            
            # D. AI Reconstruction
            cleaned = model.predict(final_input, verbose=0)
            cleaned_flat = cleaned[0].flatten()
            
            # E. Metrics Calculation
            if jamming_active and np.max(np.abs(voice)) > 0.01:
                in_snr = calculate_snr(voice, jammer_wave)
                residual_noise = voice - cleaned_flat
                out_snr = calculate_snr(cleaned_flat, residual_noise)
                st.sidebar.metric("AI Recovery Gain", f"{(out_snr - in_snr):.2f} dB")

            # F. Update Charts
            fig_in = go.Figure(data=go.Scatter(y=final_input[0].flatten(), line=dict(color='red')))
            fig_in.update_layout(height=350, margin=dict(l=0,r=0,t=0,b=0), yaxis_range=[-5, 5], template="plotly_dark")
            input_plot.plotly_chart(fig_in, use_container_width=True)
            
            fig_out = go.Figure(data=go.Scatter(y=cleaned_flat, line=dict(color='#00FF00')))
            fig_out.update_layout(height=350, margin=dict(l=0,r=0,t=0,b=0), yaxis_range=[-5, 5], template="plotly_dark")
            output_plot.plotly_chart(fig_out, use_container_width=True)
            
            time.sleep(0.01)

    except Exception as e:
        st.sidebar.error(f"Hardware Error: {e}")
        stream.stop_stream()
        stream.close()