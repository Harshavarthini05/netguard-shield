# netguard.py - SINGLE FILE PRODUCTION APP (FIXED)
import streamlit as st
import subprocess, threading, time
import pandas as pd
import plotly.express as px  # ← ADD THIS LINE!
from datetime import datetime
import os

st.set_page_config(layout="wide", page_title="NetGuard Shield")
st.title("🛡️ NetGuard Shield - PRODUCTION SINGLE APP")

# Global state
if "proxy_running" not in st.session_state:
    st.session_state.proxy_running = False
if "traffic_log" not in st.session_state:
    st.session_state.traffic_log = []

def start_proxy():
    """Start mitmproxy in background thread"""
    def proxy_thread():
        cmd = [
            "mitmproxy", "-s", "proxy.py", 
            "--listen-port", "8082",
            "--set", "console_focus=false",
            "--set", "console_event=false"
        ]
        subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        st.session_state.proxy_running = True
        st.rerun()
    
    if not st.session_state.proxy_running:
        thread = threading.Thread(target=proxy_thread, daemon=True)
        thread.start()
        st.success("🚀 Proxy started on 127.0.0.1:8082!")
        st.balloons()

def generate_demo_csv():
    """Create demo traffic data"""
    demo_data = {
        "timestamp": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")]*6,
        "host": ["testsafebrowsing.appspot.com", "httpbin.org", "phishbank.in", 
                "example.com", "malware.xyz", "google.com"],
        "method": ["GET", "GET", "POST", "GET", "GET", "GET"],
        "risk": [95, 5, 98, 2, 97, 1],
        "type": ["PHISHING", "SAFE", "BANKING_SCAM", "SAFE", "MALWARE", "SAFE"],
        "status": ["BLOCKED", "ALLOWED", "BLOCKED", "ALLOWED", "BLOCKED", "ALLOWED"]
    }
    st.session_state.traffic_log = pd.DataFrame(demo_data).to_dict('records')

# Header
col1, col2 = st.columns([1, 2])
with col1:
    st.header("🎮 Controls")
    if st.button("🚀 START PROXY", use_container_width=True):
        start_proxy()
    
    proxy_status = "🟢 LIVE" if st.session_state.proxy_running else "🔴 OFFLINE"
    st.metric("Proxy Status", proxy_status, "8082")
    st.metric("Threats Blocked", len([x for x in st.session_state.traffic_log if x["risk"] > 50]))
    
    if st.button("📊 GENERATE DEMO DATA"):
        generate_demo_csv()
        st.success("📈 Demo traffic loaded!")

with col2:
    st.header("📤 Traffic Analysis")
    if st.session_state.traffic_log:
        df = pd.DataFrame(st.session_state.traffic_log)
        st.dataframe(df.tail(10), use_container_width=True)
        
        fig = px.bar(df.tail(10), x="host", y="risk", 
                    title="Threat Risk Analysis",
                    color="risk", color_continuous_scale="RdYlGn_r")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("👆 Click 'GENERATE DEMO DATA' or set Chrome proxy 127.0.0.1:8084")

# Footer
st.header("📋 Setup Instructions")
st.code("""
1. RUN: streamlit run netguard.py
2. Chrome → Settings → Proxy → 127.0.0.1:8084
3. Click 🚀 START PROXY
4. Visit testsafebrowsing.appspot.com → BLOCKED!
""", language="bash")
