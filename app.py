import streamlit as st
import pandas as pd
import numpy as np
import time
from network_scanner import get_network_status, get_cloud_health

st.set_page_config(page_title="NetCloud Ops Dashboard", layout="wide", page_icon="🌐")

# Custom CSS for dark theme and premium feel
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .metric-card {
        background: rgba(30, 34, 45, 0.8);
        border: 1px solid rgba(80, 90, 110, 0.5);
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }
    .metric-title {
        color: #8c9bba;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 10px;
    }
    .metric-value {
        color: #ffffff;
        font-size: 2rem;
        font-weight: bold;
    }
    .status-ok { color: #00fa9a; }
    .status-warning { color: #ffae42; }
    .status-critical { color: #ff4500; }
    </style>
""", unsafe_allow_html=True)

st.title("🌐 AeroCloud NetworkOps Platform")
st.markdown("Real-time Multi-Cloud Infrastructure & Network Performance Monitoring")

# Top Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="metric-card"><div class="metric-title">Global Latency</div><div class="metric-value">42 ms</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="metric-card"><div class="metric-title">Active Nodes</div><div class="metric-value">1,024</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="metric-card"><div class="metric-title">AWS Health</div><div class="metric-value status-ok">Operational</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="metric-card"><div class="metric-title">Azure Health</div><div class="metric-value status-ok">Operational</div></div>', unsafe_allow_html=True)

st.markdown("---")

col_main, col_side = st.columns([2, 1])

with col_main:
    st.subheader("📈 Real-Time Latency (ms) Across Regions")
    
    # Simulate real-time latency data
    chart_placeholder = st.empty()
    
    # Static data for demonstration
    regions = ['us-east-1', 'eu-west-1', 'ap-south-1', 'me-south-1 (Dubai)']
    latency_data = pd.DataFrame(
        np.random.randint(20, 100, size=(20, 4)),
        columns=regions
    )
    chart_placeholder.line_chart(latency_data)

with col_side:
    st.subheader("🛡️ Security & Compliance")
    st.progress(92, text="CIS Benchmark Compliance (92%)")
    st.progress(100, text="Firewall Rules Audited (100%)")
    st.progress(78, text="Patch Management (78%)")
    
    st.subheader("☁️ Cloud Resource Utilization")
    st.bar_chart(pd.DataFrame({
        "CPU (%)": [45, 60, 30, 85],
        "Memory (%)": [65, 70, 40, 90]
    }, index=regions))

st.markdown("---")
st.subheader("📍 Active Network Nodes (Global)")
# Simulated Map Data around Dubai and other regions
map_data = pd.DataFrame(
    np.array([
        [25.2048, 55.2708], # Dubai
        [51.5074, -0.1278], # London
        [40.7128, -74.0060],# NY
        [1.3521, 103.8198]  # Singapore
    ]),
    columns=['lat', 'lon']
)
st.map(map_data, zoom=2)
