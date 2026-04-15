import streamlit as st
import requests
from streamlit_autorefresh import st_autorefresh

# -------- API URLs --------
API_SEND = "https://49tvo7zd99.execute-api.ap-south-1.amazonaws.com/send-message"
API_GET  = "https://49tvo7zd99.execute-api.ap-south-1.amazonaws.com/get-message"

st.set_page_config(page_title="Satellite Dashboard", layout="wide")

# -------- AUTO REFRESH (10 sec) --------
st_autorefresh(interval=10000, key="refresh")

# -------- HEADER --------
st.markdown("<h1 style='text-align:center;'>🛰️ Satellite Communication System</h1>", unsafe_allow_html=True)
st.markdown("---")

# -------- LAYOUT --------
col1, col2 = st.columns(2)

# -------- LEFT: SEND MESSAGE --------
with col1:
    st.subheader("📤 Send Message")

    message = st.text_area("Enter Message", height=150)
    priority = st.selectbox("Priority Level", ["HIGH", "MEDIUM", "LOW"])

    if st.button("🚀 Send Message"):
        if message.strip() == "":
            st.warning("⚠️ Please enter a message")
        else:
            data = {
                "message": message,
                "priority": priority
            }

            try:
                response = requests.post(API_SEND, json=data)

                if response.status_code == 200:
                    st.success("✅ Message sent successfully")
                else:
                    st.error(f"❌ Error: {response.text}")

            except Exception as e:
                st.error(f"❌ Connection Error: {e}")

# -------- RIGHT: LIVE MESSAGES --------
with col2:
    st.subheader("📡 Live Messages (Auto Refresh)")

    try:
        response = requests.get(API_GET)

        if response.status_code == 200:
            messages = response.json()   # ✅ DIRECT FIX

            high = medium = low = 0

            for msg in messages:
                if msg["priority"] == "HIGH":
                    high += 1
                    st.error(f"🚨 {msg['message']}")
                elif msg["priority"] == "MEDIUM":
                    medium += 1
                    st.warning(f"⚠️ {msg['message']}")
                else:
                    low += 1
                    st.success(f"ℹ️ {msg['message']}")

            st.markdown("---")
            st.subheader("📊 Statistics")

            c1, c2, c3 = st.columns(3)
            c1.metric("🚨 High", high)
            c2.metric("⚠️ Medium", medium)
            c3.metric("ℹ️ Low", low)

        else:
            st.error(f"❌ API Error: {response.text}")

    except Exception as e:
        st.error(f"❌ Error fetching messages: {e}")