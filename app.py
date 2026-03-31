






'''
import streamlit as st
from agent.email_agent import run_agent
from utils.helpers import validate_email_input

st.set_page_config(page_title="Email Reply Agent", layout="centered")

st.title("📧 Email Reply Agent (Gemini AI)")

email_input = st.text_area("Enter Email", height=200)

tone = st.selectbox(
    "Select Tone",
    ["professional", "friendly", "formal", "casual"]
)

if st.button("Generate Reply"):
    if not validate_email_input(email_input):
        st.warning("Please enter an email")
    else:
        result = run_agent(email_input, tone)

        st.subheader("🧠 Detected Intent")
        st.write(result["intent"])

        st.subheader("✉️ Suggested Reply")
        edited_reply = st.text_area(
            "Edit Reply",
            value=result["reply"],
            height=200
        )

        st.code(edited_reply, language="markdown")

        if st.button("Send (Mock)"):
            st.success("✅ Email Sent!")'''


import streamlit as st
from agent.email_agent import run_agent
from utils.helpers import validate_email_input

# Page config
st.set_page_config(
    page_title="Email AI Agent",
    page_icon="📧",
    layout="centered"
)

# 🌗 Dark Mode Toggle
mode = st.toggle("🌙 Dark Mode")

# 🎨 Dynamic CSS
if mode:
    bg_color = "linear-gradient(135deg, #0f2027, #203a43, #2c5364)"
    card_bg = "#1e1e1e"
    text_color = "white"
    input_bg = "#2b2b2b"
else:
    bg_color = "linear-gradient(135deg, #667eea, #764ba2)"
    card_bg = "white"
    text_color = "#333"
    input_bg = "white"

# Inject CSS
st.markdown(f"""
<style>
body {{
    background: {bg_color};
}}

/* Main container */
.block-container {{
    padding-top: 2rem;
}}

/* Card style */
.card {{
    background: {card_bg};
    color: {text_color};
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.2);
    margin-bottom: 20px;
}}

/* Textarea */
textarea {{
    background: {input_bg} !important;
    color: {text_color} !important;
    border-radius: 12px !important;
    border: 1px solid #ccc !important;
}}

/* Buttons */
.stButton>button {{
    background: linear-gradient(90deg, #ff7e5f, #feb47b);
    color: white;
    border: none;
    border-radius: 10px;
    height: 3em;
    font-size: 16px;
    font-weight: bold;
    transition: 0.3s;
}}

.stButton>button:hover {{
    transform: scale(1.05);
    background: linear-gradient(90deg, #43cea2, #185a9d);
}}

/* Headers */
h1, h2, h3 {{
    color: {text_color};
}}
</style>
""", unsafe_allow_html=True)

# 🌟 Header
st.markdown(f"<h1 style='text-align:center;color:{text_color};'>📧 AI Email Reply Agent</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align:center;color:gray;'>Smart replies powered by Gemini AI</p>", unsafe_allow_html=True)

# 📥 Input Card
st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("📥 Enter Email")

email_input = st.text_area(
    "",
    height=200,
    placeholder="Paste your email here..."
)

col1, col2 = st.columns(2)

with col1:
    tone = st.selectbox(
        "🎯 Tone",
        ["professional", "friendly", "formal", "casual"]
    )

with col2:
    length = st.selectbox(
        "📏 Reply Length",
        ["short", "medium", "detailed"]
    )

generate = st.button("🚀 Generate Reply")

st.markdown('</div>', unsafe_allow_html=True)

# 📤 Output Section
if generate:
    if not validate_email_input(email_input):
        st.warning("⚠️ Please enter an email")
    else:
        with st.spinner("🤖 Generating smart reply..."):
            result = run_agent(email_input, tone)

        # 🧠 Intent
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🧠 Detected Intent")
        st.success(result["intent"])
        st.markdown('</div>', unsafe_allow_html=True)

        # ✉️ Reply
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("✉️ Suggested Reply")

        edited_reply = st.text_area(
            "Edit your reply",
            value=result["reply"],
            height=200
        )

        col3, col4 = st.columns(2)

        with col3:
            if st.button("📋 Copy"):
                st.code(edited_reply)
                st.toast("Copied! Use Ctrl+C")

        with col4:
            if st.button("📤 Send"):
                st.success("✅ Email Sent Successfully!")

        st.markdown('</div>', unsafe_allow_html=True)

        # 🔍 Debug
        with st.expander("🔍 View Raw Output"):
            st.code(result)