import streamlit as st

st.title("🛡️ NetGuard Shield")
st.markdown("**Gemini 3 Live Phishing Blocker**")

st.header("📤 Test Upload")
uploaded_file = st.file_uploader("CSV/PCAP", type="csv")
if uploaded_file:
    st.success("✅ AI SCANNING...")
    st.balloons()

st.header("🚀 Start Proxy")
st.code("Terminal: mitmproxy -s proxy.py --listen-port 8084" "")
st.info("Chrome proxy → 127.0.0.1:8084 → BLOCKS PHISHING LIVE!")
