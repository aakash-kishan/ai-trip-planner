import streamlit as st
import requests
import datetime
from streamlit_chat import message  # pip install streamlit-chat
import os

BASE_URL = "https://ai-trip-planner-backend-ek2x.onrender.com"  # Backend endpoint

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="AI Trip Planner 🌍",
    page_icon="🧳",
    layout="centered",
    initial_sidebar_state="expanded",
)

# --- LOAD CUSTOM CSS ---
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

css_path = os.path.join("assets", "styles.css")
if os.path.exists(css_path):
    load_css(css_path)

# --- SIDEBAR ---
st.sidebar.title("✈️ AI Trip Planner")
st.sidebar.markdown("""
Welcome to your **AI Travel Assistant**!  
Plan dream trips with one prompt — hotels, itinerary, attractions & more.

**Quick Ideas:**
- 🌴 “Plan a 5-day Goa beach trip”
- 🏔️ “Create a weekend trek itinerary near Himachal”
- 🍜 “Food & culture trip across Thailand”
""")
st.sidebar.markdown("---")
st.sidebar.markdown("🌐 Backend: [Running Locally](http://localhost:8000)")

# --- TITLE ---
st.markdown("<h1 class='main-title'>🌍 AI Trip Planner</h1>", unsafe_allow_html=True)
st.caption("Your smart travel companion that builds personalized itineraries in seconds.")

# --- INITIALIZE SESSION ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- DISPLAY CHAT HISTORY ---
chat_container = st.container()
with chat_container:
    for chat in st.session_state.messages:
        if chat["role"] == "user":
            message(chat["content"], is_user=True, key=chat["time"])
        else:
            message(chat["content"], key=chat["time"])

# --- INPUT BOX ---
st.markdown("---")
with st.container():
    st.markdown("<div class='input-container'>", unsafe_allow_html=True)
    user_input = st.text_input(
        "💬 Ask me to plan your trip...",
        placeholder="e.g., Plan a 7-day trip to Bali with adventure activities",
        key="input",
    )

    if st.button("✈️ Generate Plan"):
        if user_input.strip():
            st.session_state.messages.append({
                "role": "user",
                "content": user_input,
                "time": str(datetime.datetime.now())
            })

            with st.spinner("🧠 Crafting your itinerary..."):
                try:
                    payload = {"question": user_input}
                    response = requests.post(f"{BASE_URL}/query", json=payload)

                    if response.status_code == 200:
                        answer = response.json().get("answer", "No answer returned.")
                        formatted_answer = f"""
**🗓️ Generated:** {datetime.datetime.now().strftime('%Y-%m-%d at %H:%M')}  
**🤖 Created by:** Aakash's AI Travel Agent  

---

{answer}

---

> ⚠️ *Please double-check information like prices and travel restrictions.*
"""
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": formatted_answer,
                            "time": str(datetime.datetime.now())
                        })
                    else:
                        st.error(f"❌ Bot failed to respond: {response.text}")
                except Exception as e:
                    st.error(f"⚠️ Error: {e}")
            st.rerun()
        else:
            st.warning("Please type a travel query first ✈️")
    st.markdown("</div>", unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("""
<div class='footer'>
Made with ❤️ by <b>Aakash Kishan</b> — Powered by <b>Streamlit + FastAPI</b>
</div>
""", unsafe_allow_html=True)
